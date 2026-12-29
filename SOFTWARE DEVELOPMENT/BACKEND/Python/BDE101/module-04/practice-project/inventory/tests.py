from decimal import Decimal
from unittest.mock import patch
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.db import IntegrityError, transaction
from django.urls import reverse
from rest_framework.test import APITestCase, APIClient
from drf_spectacular.generators import SchemaGenerator
from .models import Product
from .serializers import ProductSerializer

class InventoryAPITests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.one = Product.objects.create(sku="P001", name="Notebook", category="stationery", quantity=12, price=Decimal("25.00"))
        Product.objects.create(sku="P002", name="Pen", category="stationery", quantity=5, price=Decimal("8.00"))
        Product.objects.create(sku="P003", name="USB Cable", category="electronics", quantity=0, price=Decimal("79.00"))
        cls.staff = get_user_model().objects.create_user(username="staffdemo", is_staff=True)
        cls.reader = get_user_model().objects.create_user(username="readerdemo")

    def payload(self):
        return {"sku": "P004", "name": "Marker", "category": "stationery", "quantity": 7, "price": "12.50"}

    def test_health_and_version(self):
        self.assertEqual(self.client.get(reverse("health")).json(), {"status": "ready"})
        self.assertEqual(self.client.post(reverse("health"), {}, format="json").status_code, 405)
        self.assertEqual(self.client.get("/api/v2/products/").status_code, 404)

    def test_public_list_and_detail(self):
        data = self.client.get(reverse("product-list")).json()
        self.assertEqual(data["count"], 3)
        self.assertEqual([item["sku"] for item in data["results"]], ["P001", "P002"])
        self.assertEqual(self.client.get(reverse("product-detail", args=[self.one.pk])).json()["price"], "25.00")
        self.assertEqual(self.client.get(reverse("product-detail", args=[999999])).status_code, 404)

    def test_write_authorization(self):
        self.assertEqual(self.client.post(reverse("product-list"), self.payload(), format="json").status_code, 401)
        self.client.force_authenticate(user=self.reader)
        self.assertEqual(self.client.post(reverse("product-list"), self.payload(), format="json").status_code, 403)
        self.assertFalse(Product.objects.filter(sku="P004").exists())

    def test_create_and_patch(self):
        self.client.force_authenticate(user=self.staff)
        reply = self.client.post(reverse("product-list"), self.payload(), format="json")
        self.assertEqual(reply.status_code, 201)
        url = reverse("product-detail", args=[reply.json()["id"]])
        reply = self.client.patch(url, {"quantity": 9}, format="json")
        self.assertEqual(reply.status_code, 200)
        self.assertEqual(reply.json()["quantity"], 9)
        self.assertEqual(Product.objects.get(sku="P004").quantity, 9)

    def test_put_and_delete(self):
        self.client.force_authenticate(user=self.staff)
        url = reverse("product-detail", args=[self.one.pk])
        data = {"sku": "P001", "name": "New Notebook", "category": "stationery", "quantity": 15, "price": "27.50"}
        self.assertEqual(self.client.put(url, data, format="json").status_code, 200)
        self.assertEqual(self.client.delete(url).status_code, 204)
        self.assertFalse(Product.objects.filter(pk=self.one.pk).exists())
        self.assertEqual(self.client.delete(url).status_code, 404)

    def test_invalid_and_duplicate_inputs(self):
        self.client.force_authenticate(user=self.staff)
        url = reverse("product-list")
        self.assertEqual(self.client.post(url, {**self.payload(), "quantity": -1}, format="json").status_code, 400)
        self.assertEqual(self.client.post(url, {**self.payload(), "sku": "P001"}, format="json").status_code, 400)
        self.assertEqual(self.client.post(url, {**self.payload(), "price": "-1.00"}, format="json").status_code, 400)
        self.assertEqual(Product.objects.count(), 3)

    def test_database_constraint(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Product.objects.create(sku="P999", name="Invalid", category="sample", quantity=1, price=Decimal("-1.00"))
        self.assertEqual(Product.objects.count(), 3)

    def test_search_filter_ordering(self):
        url = reverse("product-list")
        data = self.client.get(url, {"category": "stationery", "ordering": "-quantity"}).json()
        self.assertEqual([row["sku"] for row in data["results"]], ["P001", "P002"])
        data = self.client.get(url, {"search": "USB"}).json()
        self.assertEqual([row["sku"] for row in data["results"]], ["P003"])
        self.assertEqual(self.client.get(url, {"category": "missing"}).json()["count"], 0)

    def test_pagination(self):
        url = reverse("product-list")
        self.assertEqual([row["sku"] for row in self.client.get(url, {"page": 2}).json()["results"]], ["P003"])
        self.assertEqual(self.client.get(url, {"page": 99}).status_code, 404)
        Product.objects.bulk_create([Product(sku=f"EX{i:02}", name="Extra", category="sample", quantity=0, price=Decimal("1.00")) for i in range(25)])
        self.assertEqual(len(self.client.get(url, {"page_size": 999}).json()["results"]), 20)
        self.assertEqual(self.client.get(url, {"page_size": 999}).json()["count"], 28)

    def test_conflict_response(self):
        # Simulate a database constraint race after validation; no real concurrent claim.
        self.client.force_authenticate(user=self.staff)
        with patch("inventory.serializers.ProductSerializer.save", side_effect=IntegrityError("internal detail")):
            reply = self.client.post(reverse("product-list"), self.payload(), format="json")
        self.assertEqual(reply.status_code, 409)
        self.assertNotIn("internal detail", str(reply.json()))
        self.assertFalse(Product.objects.filter(sku="P004").exists())

    def test_schema(self):
        schema = SchemaGenerator().get_schema(request=None, public=True)
        self.assertIn("openapi", schema)
        self.assertIn("get", schema["paths"]["/api/v1/products/"])
        self.assertIn("post", schema["paths"]["/api/v1/products/"])
        self.assertTrue(any("patch" in ops and "delete" in ops for path, ops in schema["paths"].items()
                            if path.startswith("/api/v1/products/") and "{" in path))
        self.assertEqual(self.client.get(reverse("schema"), HTTP_ACCEPT="application/vnd.oai.openapi+json").status_code, 200)

    def test_serializer_and_seed(self):
        self.assertEqual(ProductSerializer(self.one).data["sku"], "P001")
        call_command("seed_demo")
        call_command("seed_demo")
        self.assertEqual(Product.objects.count(), 3)

    def test_malformed_json(self):
        self.client.force_authenticate(user=self.staff)
        reply = self.client.post(reverse("product-list"), "{", content_type="application/json")
        self.assertEqual(reply.status_code, 400)
        self.assertEqual(Product.objects.count(), 3)
