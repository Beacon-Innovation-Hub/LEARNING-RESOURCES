from collections.abc import Mapping

from rest_framework import serializers

from .models import Order

class CreateOrderSerializer(serializers.Serializer):
    sku = serializers.SlugField(max_length=16)
    quantity = serializers.IntegerField(min_value=1, max_value=50)

    def to_internal_value(self, data):
        if isinstance(data, Mapping):
            if set(data) - {"sku", "quantity"}:
                raise serializers.ValidationError({"detail": "Only sku and quantity may be supplied."})
            # Strict JSON integer contract: reject boolean, string and float representations.
            if "quantity" in data and type(data["quantity"]) is not int:
                raise serializers.ValidationError({"quantity": "A JSON integer is required."})
        return super().to_internal_value(data)

class OrderSerializer(serializers.ModelSerializer):
    sku = serializers.CharField(source="product.sku", read_only=True)

    class Meta:
        model = Order
        fields = ["id", "sku", "quantity", "unit_price", "total", "created_at"]
        read_only_fields = fields
