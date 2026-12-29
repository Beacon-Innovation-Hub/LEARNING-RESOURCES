from decimal import Decimal
from rest_framework import serializers
from .models import Product

class HealthSerializer(serializers.Serializer):
    status = serializers.CharField()

class ProductSerializer(serializers.ModelSerializer):
    quantity = serializers.IntegerField(min_value=0)
    price = serializers.DecimalField(max_digits=10, decimal_places=2, min_value=Decimal("0.00"))

    class Meta:
        model = Product
        fields = ["id", "sku", "name", "category", "quantity", "price"]
        read_only_fields = ["id"]
