from io import StringIO
from unittest.mock import patch

from django.core.management import call_command
from django.db import DatabaseError
from django.test import TestCase

from .models import Item


class DeployLabTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo", stdout=StringIO())

    def test_list_contract(self):
        response = self.client.get("/api/v1/items/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"items": [
            {"sku": "DEMO-01", "name": "Notebook", "stock": 12},
            {"sku": "DEMO-02", "name": "Cable", "stock": 8},
            {"sku": "DEMO-03", "name": "Pencil", "stock": 20},
        ], "count": 3})

    def test_read_only_interface(self):
        self.assertEqual(self.client.post("/api/v1/items/", {"sku": "new"}).status_code, 405)
        self.assertEqual(Item.objects.count(), 3)

    def test_unknown_query_parameter(self):
        self.assertEqual(self.client.get("/api/v1/items/?extra=1").status_code, 400)

    def test_live_independent_of_database(self):
        with self.assertNumQueries(0):
            response = self.client.get("/health/live/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "alive"})

    def test_ready_checks_read(self):
        with self.assertNumQueries(1):
            response = self.client.get("/health/ready/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ready"})

    def test_readiness_failure_is_generic(self):
        with patch("inventory.views.Item.objects.order_by", side_effect=DatabaseError("private")):
            response = self.client.get("/health/ready/")
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json(), {"status": "not_ready"})

    def test_list_failure_is_generic(self):
        with patch("inventory.views.Item.objects.order_by", side_effect=DatabaseError("private")):
            response = self.client.get("/api/v1/items/")
        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json(), {"detail": "Service temporarily unavailable"})

    def test_health_responses_not_cached(self):
        for path in ("/health/live/", "/health/ready/", "/api/v1/items/"):
            self.assertIn("no-store", self.client.get(path)["Cache-Control"])

    def test_seed_is_idempotent_and_preserves_existing_values(self):
        Item.objects.filter(sku="DEMO-01").update(stock=14)
        call_command("seed_demo", stdout=StringIO())
        self.assertEqual(Item.objects.count(), 3)
        self.assertEqual(Item.objects.get(sku="DEMO-01").stock, 14)
