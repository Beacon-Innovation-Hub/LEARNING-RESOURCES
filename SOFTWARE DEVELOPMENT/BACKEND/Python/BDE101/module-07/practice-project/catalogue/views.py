from django.http import JsonResponse
from django.views.decorators.http import require_GET

from .selectors import baseline_catalogue, optimized_catalogue
from .services import cached_catalogue


def catalogue_response(request, selector):
    raw = request.GET.get("limit", "5")
    if (
        set(request.GET) - {"limit"}
        or len(request.GET.getlist("limit")) > 1
        or not raw.isascii() or not raw.isdigit()
        or len(raw) > 2 or not 1 <= int(raw) <= 20
    ):
        return JsonResponse({"error": "limit must be an integer from 1 to 20"}, status=400)
    limit = int(raw)
    items = selector(limit)
    return JsonResponse({"items": items, "count": len(items), "limit": limit})


@require_GET
def baseline(request):
    return catalogue_response(request, baseline_catalogue)


@require_GET
def optimized(request):
    return catalogue_response(request, optimized_catalogue)


@require_GET
def cached(request):
    if request.GET:
        return JsonResponse({"error": "Cached endpoint uses a fixed limit of 5"}, status=400)
    items, hit = cached_catalogue()
    return JsonResponse({"items": items, "count": len(items), "limit": 5, "cache_hit": hit})
