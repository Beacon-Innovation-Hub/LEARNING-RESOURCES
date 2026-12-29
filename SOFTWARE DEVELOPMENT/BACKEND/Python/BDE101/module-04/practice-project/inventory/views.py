from django.db import IntegrityError, transaction
from rest_framework import filters, status, viewsets
from rest_framework.exceptions import APIException
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter
from .models import Product
from .pagination import ProductPagination
from .permissions import StaffWriteReadOnly
from .serializers import HealthSerializer, ProductSerializer

class Conflict(APIException):
    status_code = status.HTTP_409_CONFLICT
    default_detail = "The record could not be saved due to a data conflict."
    default_code = "conflict"

class HealthView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(responses=HealthSerializer)
    def get(self, request):
        return Response({"status": "ready"})

@extend_schema_view(list=extend_schema(parameters=[
    OpenApiParameter(name="category", type=str, description="Exact category match.")
]))
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by("sku")
    serializer_class = ProductSerializer
    permission_classes = [StaffWriteReadOnly]
    pagination_class = ProductPagination
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["sku", "name", "category"]
    ordering_fields = ["sku", "name", "quantity", "price"]
    ordering = ["sku"]

    def get_queryset(self):
        queryset = super().get_queryset()
        category = self.request.query_params.get("category")
        if self.action == "list" and category:
            queryset = queryset.filter(category=category)
        return queryset

    def _save_safely(self, serializer):
        try:
            with transaction.atomic():
                serializer.save()
        except IntegrityError as exc:
            raise Conflict() from exc

    def perform_create(self, serializer):
        self._save_safely(serializer)

    def perform_update(self, serializer):
        self._save_safely(serializer)
