from decimal import Decimal
from unittest import TestCase
from unittest.mock import Mock

from orders.pricing import quote_total

class RegressionTests(TestCase):
    def test_threshold_regression(self):
        # Acceptance rule: the discount starts at 10, not 11.
        self.assertEqual(quote_total(Decimal("25.00"), 10), Decimal("225.00"))

    def test_mocked_collaborator_is_explicit(self):
        # A pure code example of a controlled dependency, not an external API call.
        price_lookup = Mock(return_value=Decimal("25.00"))
        sku = "P001"
        total = quote_total(price_lookup(sku), 10)
        self.assertEqual(total, Decimal("225.00"))
        price_lookup.assert_called_once_with("P001")
