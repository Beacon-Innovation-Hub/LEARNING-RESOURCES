from django.db import models

class Product(models.Model):
    sku = models.SlugField(max_length=16, unique=True)
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=40)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        ordering = ["sku"]
        constraints = [
            models.CheckConstraint(condition=models.Q(quantity__gte=0), name="inventory_quantity_nonnegative"),
            models.CheckConstraint(condition=models.Q(price__gte=0), name="inventory_price_nonnegative"),
        ]

    def __str__(self):
        return f"{self.sku}: {self.name}"
