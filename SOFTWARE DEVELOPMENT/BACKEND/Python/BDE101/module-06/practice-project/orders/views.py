from rest_framework import mixins, status, viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Order
from .serializers import CreateOrderSerializer, OrderSerializer
from .services import UnavailableProduct, place_order

class OrderViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin,
                   mixins.CreateModelMixin, viewsets.GenericViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return super().get_queryset().filter(owner=self.request.user).select_related("product")

    def create(self, request, *args, **kwargs):
        serializer = CreateOrderSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            order = place_order(owner=request.user, **serializer.validated_data)
        except UnavailableProduct as exc:
            raise ValidationError({"sku": "Product unavailable."}) from exc
        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)
