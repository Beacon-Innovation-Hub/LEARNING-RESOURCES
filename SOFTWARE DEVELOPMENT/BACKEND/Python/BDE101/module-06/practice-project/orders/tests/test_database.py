from decimal import Decimal
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.db import IntegrityError, transaction
from django.test import TestCase, TransactionTestCase

from orders.models import Order, OrderEvent, Product
from orders.services import UnavailableProduct, place_order

class OrderDatabaseTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.owner = get_user_model().objects.create_user(username="qa-owner")
        cls.product = Product.objects.create(sku="P001", unit_price=Decimal("25.00"))
        Product.objects.create(sku="P002", unit_price=Decimal("10.00"), active=False)

    def test_product_unique_sku(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Product.objects.create(sku="P001", unit_price=Decimal("5.00"))
        self.assertEqual(Product.objects.filter(sku="P001").count(), 1)

    def test_database_price_constraint(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Product.objects.create(sku="P003", unit_price=Decimal("0.00"))
        self.assertFalse(Product.objects.filter(sku="P003").exists())

    def test_database_quantity_bounds(self):
        for quantity in (0, 51):
            with self.subTest(quantity=quantity), self.assertRaises(IntegrityError), transaction.atomic():
                Order.objects.create(owner=self.owner, product=self.product, quantity=quantity,
                                     unit_price=Decimal("25.00"), total=Decimal("25.00"))
        self.assertEqual(Order.objects.count(), 0)

    def test_database_money_constraints(self):
        for price, total in ((Decimal("0.00"), Decimal("1.00")), (Decimal("1.00"), Decimal("-1.00"))):
            with self.subTest(price=price, total=total), self.assertRaises(IntegrityError), transaction.atomic():
                Order.objects.create(owner=self.owner, product=self.product, quantity=1, unit_price=price, total=total)
        self.assertEqual(Order.objects.count(), 0)

    def test_order_and_event_and_snapshot(self):
        order = place_order(owner=self.owner, sku="P001", quantity=10)
        self.assertEqual(order.total, Decimal("225.00"))
        self.assertEqual(order.creation_event.kind, "created")
        Product.objects.filter(pk=self.product.pk).update(unit_price=Decimal("30.00"))
        order.refresh_from_db()
        self.assertEqual(order.unit_price, Decimal("25.00"))
        self.assertEqual(order.total, Decimal("225.00"))

    def test_unavailable_product_has_no_writes(self):
        for sku in ("MISSING", "P002"):
            with self.subTest(sku=sku), self.assertRaises(UnavailableProduct):
                place_order(owner=self.owner, sku=sku, quantity=1)
        self.assertEqual(Order.objects.count(), 0)
        self.assertEqual(OrderEvent.objects.count(), 0)

    def test_event_failure_rolls_back_order(self):
        with patch("orders.services.OrderEvent.objects.create", side_effect=RuntimeError("test failure")):
            with self.assertRaises(RuntimeError):
                place_order(owner=self.owner, sku="P001", quantity=1)
        self.assertEqual(Order.objects.count(), 0)
        self.assertEqual(OrderEvent.objects.count(), 0)

    def test_on_commit_audit_callback(self):
        with self.assertLogs("orderlab.audit", level="INFO") as evidence:
            with self.captureOnCommitCallbacks(execute=True) as callbacks:
                order = place_order(owner=self.owner, sku="P001", quantity=2)
            self.assertEqual(len(callbacks), 1)
        self.assertIn(f"order_created id={order.pk}", " ".join(evidence.output))

    def test_rollback_does_not_schedule_audit(self):
        with self.captureOnCommitCallbacks(execute=True) as callbacks:
            with self.assertRaises(RuntimeError), transaction.atomic():
                place_order(owner=self.owner, sku="P001", quantity=1)
                raise RuntimeError("fictional outer failure")
        self.assertEqual(callbacks, [])
        self.assertEqual(Order.objects.count(), 0)
        self.assertEqual(OrderEvent.objects.count(), 0)

class CommittedOrderTests(TransactionTestCase):
    def test_real_commit_persists_and_logs(self):
        owner = get_user_model().objects.create_user(username="qa-committed")
        Product.objects.create(sku="P001", unit_price=Decimal("25.00"))
        with self.assertLogs("orderlab.audit", level="INFO") as evidence:
            order = place_order(owner=owner, sku="P001", quantity=1)
        self.assertEqual(Order.objects.get(pk=order.pk).creation_event.kind, "created")
        self.assertIn(f"order_created id={order.pk}", " ".join(evidence.output))
