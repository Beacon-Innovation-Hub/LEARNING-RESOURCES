"""Pure fictional pricing rule, in ZAR; no tax or payment logic."""
from decimal import Decimal, ROUND_HALF_UP

CENT = Decimal("0.01")
MAX_PRICE = Decimal("9999999.99")
DISCOUNT = Decimal("0.90")

class PricingError(ValueError):
    """Inputs are outside the documented quote contract."""

def quote_total(unit_price: Decimal, quantity: int) -> Decimal:
    if type(quantity) is not int or not 1 <= quantity <= 50:
        raise PricingError("Quantity must be an integer from 1 to 50.")
    if (not isinstance(unit_price, Decimal) or not unit_price.is_finite()
            or not CENT <= unit_price <= MAX_PRICE or unit_price != unit_price.quantize(CENT)):
        raise PricingError("Unit price must be a positive Decimal with at most two decimal places.")
    subtotal = unit_price * quantity
    if quantity >= 10:
        subtotal *= DISCOUNT
    return subtotal.quantize(CENT, rounding=ROUND_HALF_UP)
