import logging

from django.core.cache import cache
from django.core.validators import validate_slug
from django.db import transaction
from django.utils import timezone
from redis.exceptions import RedisError

from .models import Product, ReportJob
from .selectors import category_counts, optimized_catalogue

logger = logging.getLogger(__name__)
CACHE_KEY = "public-catalogue-v1:first5"
CACHE_TTL = 30


def invalidate_catalogue():
    try:
        cache.delete(CACHE_KEY)
    except RedisError:
        logger.warning("Catalogue cache unavailable during invalidation")


def cached_catalogue():
    try:
        items = cache.get(CACHE_KEY)
        if items is not None:
            return items, True
    except RedisError:
        logger.warning("Catalogue cache unavailable; reading database")
    items = optimized_catalogue()
    try:
        cache.set(CACHE_KEY, items, CACHE_TTL)
    except RedisError:
        logger.warning("Catalogue cache unavailable during refill")
    return items, False


@transaction.atomic
def rename_product(sku, name):
    if not isinstance(name, str) or not name.strip() or len(name) > 100:
        raise ValueError("name must contain 1–100 characters")
    product = Product.objects.get(sku=sku)
    product.name = name.strip()
    product.save(update_fields=["name"])
    transaction.on_commit(invalidate_catalogue, robust=True)


def enqueue_report(key):
    validate_slug(key)
    if not 1 <= len(key) <= 40:
        raise ValueError("key must contain 1–40 characters")
    job, _ = ReportJob.objects.get_or_create(key=key)
    return job


@transaction.atomic
def process_report(key):
    job = ReportJob.objects.select_for_update().get(key=key)
    if job.state == "completed":
        return job
    job.result = category_counts()
    job.state = "completed"
    job.completed_at = timezone.now()
    job.save(update_fields=["result", "state", "completed_at"])
    return job
