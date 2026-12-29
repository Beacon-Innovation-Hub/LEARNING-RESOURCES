from decimal import Decimal
from unittest import TestCase

from orders.pricing import PricingError, quote_total

class PricingTests(TestCase):
    def test_one_item(self):
        self.assertEqual(quote_total(Decimal("19.99"), 1), Decimal("19.99"))

    def test_below_discount_boundary(self):
        self.assertEqual(quote_total(Decimal("25.00"), 9), Decimal("225.00"))

    def test_discount_starts_at_ten(self):
        self.assertEqual(quote_total(Decimal("25.00"), 10), Decimal("225.00"))

    def test_discount_above_boundary(self):
        self.assertEqual(quote_total(Decimal("25.00"), 11), Decimal("247.50"))

    def test_half_cent_rounding_regression(self):
        # 0.05 x 11 x 0.90 = 0.495, rounded half up once to 0.50.
        self.assertEqual(quote_total(Decimal("0.05"), 11), Decimal("0.50"))

    def test_maximum_quantity(self):
        self.assertEqual(quote_total(Decimal("25.00"), 50), Decimal("1125.00"))
        self.assertEqual(quote_total(Decimal("9999999.99"), 50), Decimal("449999999.55"))

    def test_invalid_quantities(self):
        for quantity in (0, -1, 51, True, 1.5, "2", None):
            with self.subTest(quantity=quantity), self.assertRaises(PricingError):
                quote_total(Decimal("25.00"), quantity)

    def test_invalid_prices(self):
        for price in (Decimal("0"), Decimal("-0.01"), Decimal("0.011"), Decimal("NaN"),
                      Decimal("Infinity"), Decimal("10000000"), 25.0, "25.00"):
            with self.subTest(price=price), self.assertRaises(PricingError):
                quote_total(price, 1)
