from decimal import Decimal

from django.conf import settings
from django.db import models

class Product(models.Model):
    sku = models.SlugField(max_length=16, unique=True)
    unit_price = models.DecimalField(max_digits=9, decimal_places=2)
    active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=models.Q(unit_price__gte=Decimal("0.01")), name="product_positive_price"),
        ]

class Order(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=9, decimal_places=2)
    total = models.DecimalField(max_digits=12, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["id"]
        constraints = [
            models.CheckConstraint(condition=models.Q(quantity__gte=1, quantity__lte=50), name="order_quantity_range"),
            models.CheckConstraint(condition=models.Q(unit_price__gte=Decimal("0.01")), name="order_positive_price"),
            models.CheckConstraint(condition=models.Q(total__gte=0), name="order_nonnegative_total"),
        ]

class OrderEvent(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name="creation_event")
    kind = models.CharField(max_length=20, default="created")
