import logging

from django.db import DatabaseError
from django.http import JsonResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_safe
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Item
from .serializers import ItemSerializer

logger = logging.getLogger(__name__)


@never_cache
@require_safe
def live(request):
    return JsonResponse({"status": "alive"})


@never_cache
@require_safe
def ready(request):
    try:
        # A successful read checks connectivity, table existence and read permission.
        list(Item.objects.order_by("id").values_list("id", flat=True)[:1])
    except DatabaseError:
        logger.warning("Readiness check failed: database read unavailable")
        return JsonResponse({"status": "not_ready"}, status=503)
    return JsonResponse({"status": "ready"})


@never_cache
@api_view(["GET"])
def items(request):
    if request.query_params:
        return Response({"detail": "Query parameters are not supported"}, status=400)
    try:
        rows = list(Item.objects.order_by("sku")[:20])
    except DatabaseError:
        logger.warning("Catalogue read unavailable")
        return Response({"detail": "Service temporarily unavailable"}, status=503)
    return Response({"items": ItemSerializer(rows, many=True).data, "count": len(rows)})
