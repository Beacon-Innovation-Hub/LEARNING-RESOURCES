import logging

from django.db import transaction

from .models import Order, OrderEvent, Product
from .pricing import quote_total

logger = logging.getLogger("orderlab.audit")

class UnavailableProduct(ValueError):
    """The SKU isn't available for ordering."""

@transaction.atomic
def place_order(*, owner, sku, quantity):
    try:
        product = Product.objects.get(sku=sku, active=True)
    except Product.DoesNotExist as exc:
        raise UnavailableProduct("Product unavailable.") from exc
    total = quote_total(product.unit_price, quantity)
    order = Order.objects.create(
        owner=owner, product=product, quantity=quantity,
        unit_price=product.unit_price, total=total,
    )
    OrderEvent.objects.create(order=order)
    # Log only after commit; do not imply an order committed after rollback.
    transaction.on_commit(lambda: logger.info("order_created id=%s", order.pk), robust=True)
    return order
