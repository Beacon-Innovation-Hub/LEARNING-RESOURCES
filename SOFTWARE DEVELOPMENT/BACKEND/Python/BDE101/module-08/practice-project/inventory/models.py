from django.db import models


class Item(models.Model):
    sku = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    stock = models.PositiveIntegerField(default=0)
