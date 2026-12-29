from base64 import b64encode
from decimal import Decimal
from secrets import token_urlsafe
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APIClient, APITestCase

from orders.models import Order, OrderEvent, Product
from orders.services import place_order

class OrderAPITests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.password = token_urlsafe(24)
        cls.owner = User.objects.create_user(username="qa-owner", password=cls.password)
        cls.other = User.objects.create_user(username="qa-other", password=token_urlsafe(24))
        Product.objects.create(sku="P001", unit_price=Decimal("25.00"))
        Product.objects.create(sku="P002", unit_price=Decimal("10.00"), active=False)
        cls.first = place_order(owner=cls.owner, sku="P001", quantity=1)
        cls.second = place_order(owner=cls.other, sku="P001", quantity=2)

    def setUp(self):
        self.url = reverse("order-list")

    def authenticate(self):
        self.client.force_authenticate(user=self.owner)

    def detail(self, order):
        return reverse("order-detail", args=[order.pk])

    def test_anonymous_is_rejected(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response["WWW-Authenticate"].split()[0], "Basic")

    def test_real_authentication(self):
        # Credentials are generated for this disposable test database only.
        encoded = b64encode(f"{self.owner.username}:{self.password}".encode()).decode()
        self.client.credentials(HTTP_AUTHORIZATION="Basic " + encoded)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual([row["id"] for row in response.json()], [self.first.pk])
        self.client.credentials(HTTP_AUTHORIZATION="Basic invalid-fixture")
        self.assertEqual(self.client.get(self.url).status_code, 401)

    def test_list_scope_and_schema(self):
        self.authenticate()
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 1)
        self.assertEqual(set(response.json()[0]), {"id", "sku", "quantity", "unit_price", "total", "created_at"})
        self.assertEqual(response.json()[0]["id"], self.first.pk)
        self.assertEqual(response.json()[0]["unit_price"], "25.00")

    def test_detail_scope(self):
        self.authenticate()
        self.assertEqual(self.client.get(self.detail(self.first)).status_code, 200)
        self.assertEqual(self.client.get(self.detail(self.second)).status_code, 404)

    def test_create_exact_money_and_database_effect(self):
        self.authenticate()
        response = self.client.post(self.url, {"sku": "P001", "quantity": 10}, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["total"], "225.00")
        order = Order.objects.get(pk=response.json()["id"])
        self.assertEqual(order.owner_id, self.owner.pk)
        self.assertEqual(order.total, Decimal("225.00"))
        self.assertTrue(OrderEvent.objects.filter(order=order).exists())
        self.assertEqual(Order.objects.count(), 3)

    def test_boundary_quantity_contract(self):
        self.authenticate()
        for quantity, total in ((1, "25.00"), (9, "225.00"), (10, "225.00"), (11, "247.50"), (50, "1125.00")):
            with self.subTest(quantity=quantity):
                response = self.client.post(self.url, {"sku": "P001", "quantity": quantity}, format="json")
                self.assertEqual(response.status_code, 201)
                self.assertEqual(response.json()["total"], total)
        self.assertEqual(Order.objects.count(), 7)

    def test_reject_invalid_quantity(self):
        self.authenticate()
        for quantity in (0, 51, True, 1.5, "2", None):
            with self.subTest(quantity=quantity):
                response = self.client.post(self.url, {"sku": "P001", "quantity": quantity}, format="json")
                self.assertEqual(response.status_code, 400)
        self.assertEqual(Order.objects.count(), 2)

    def test_reject_server_managed_fields(self):
        self.authenticate()
        for field, value in (("owner", self.other.pk), ("total", "0.01"), ("unit_price", "0.01")):
            with self.subTest(field=field):
                response = self.client.post(self.url, {"sku": "P001", "quantity": 1, field: value}, format="json")
                self.assertEqual(response.status_code, 400)
        self.assertEqual(Order.objects.count(), 2)

    def test_missing_and_unavailable_product(self):
        self.authenticate()
        for payload in ({"sku": "P001"}, {"quantity": 1}, {"sku": "P002", "quantity": 1},
                        {"sku": "MISSING", "quantity": 1}):
            with self.subTest(payload=payload):
                self.assertEqual(self.client.post(self.url, payload, format="json").status_code, 400)
        self.assertEqual(Order.objects.count(), 2)

    def test_non_object_and_malformed_json(self):
        self.authenticate()
        self.assertEqual(self.client.post(self.url, ["P001", 1], format="json").status_code, 400)
        self.assertEqual(self.client.post(self.url, "{", content_type="application/json").status_code, 400)

    def test_no_update_or_delete_endpoint(self):
        self.authenticate()
        url = self.detail(self.first)
        self.assertEqual(self.client.patch(url, {"quantity": 50}, format="json").status_code, 405)
        self.assertEqual(self.client.delete(url).status_code, 405)
        self.first.refresh_from_db()
        self.assertEqual(self.first.quantity, 1)

    def test_session_csrf_is_enforced_when_requested(self):
        browser = APIClient(enforce_csrf_checks=True)
        browser.force_login(self.owner)
        response = browser.post(self.url, {"sku": "P001", "quantity": 1}, format="json")
        self.assertEqual(response.status_code, 403)
        self.assertEqual(Order.objects.count(), 2)

    def test_unexpected_error_returns_safe_json_and_evidence(self):
        self.authenticate()
        with patch("orders.views.place_order", side_effect=RuntimeError("private-test-detail")):
            with self.assertLogs("orderlab.audit", level="ERROR") as evidence:
                response = self.client.post(self.url, {"sku": "P001", "quantity": 1}, format="json")
        self.assertEqual(response.status_code, 500)
        self.assertEqual(response.json(), {"detail": "Unexpected server error."})
        log = " ".join(evidence.output)
        self.assertIn("type=RuntimeError", log)
        self.assertNotIn("private-test-detail", log)
        self.assertEqual(Order.objects.count(), 2)
