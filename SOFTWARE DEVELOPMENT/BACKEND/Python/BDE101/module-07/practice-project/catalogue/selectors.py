from django.db.models import Count

from .models import Product


def public_products(limit):
    if type(limit) is not int or not 1 <= limit <= 20:
        raise ValueError("limit must be an integer from 1 to 20")
    return Product.objects.filter(active=True).order_by("id")[:limit]


def serialize_products(products):
    return [
        {
            "sku": product.sku,
            "name": product.name,
            "category": product.category.name,
            "tags": [tag.name for tag in product.tags.all()],
        }
        for product in products
    ]


def baseline_catalogue(limit=5):
    return serialize_products(public_products(limit))


def optimized_catalogue(limit=5):
    return serialize_products(public_products(limit).select_related("category").prefetch_related("tags"))


def category_counts():
    return list(
        Product.objects.filter(active=True).values("category__slug")
        .annotate(total=Count("id")).order_by("category__slug")
    )
