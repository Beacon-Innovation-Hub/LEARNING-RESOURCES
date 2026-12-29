from django.core.management.base import BaseCommand
from django.db import transaction

from catalogue.models import Category, Product, Tag
from catalogue.services import invalidate_catalogue


class Command(BaseCommand):
    help = "Create or refresh only the synthetic BDE101 demo catalogue."

    @transaction.atomic
    def handle(self, *args, **options):
        accessory, _ = Category.objects.update_or_create(slug="accessories", defaults={"name": "Accessories"})
        stationery, _ = Category.objects.update_or_create(slug="stationery", defaults={"name": "Stationery"})
        desk, _ = Tag.objects.update_or_create(slug="desk", defaults={"name": "Desk"})
        study, _ = Tag.objects.update_or_create(slug="study", defaults={"name": "Study"})
        for index in range(1, 9):
            product, _ = Product.objects.update_or_create(
                sku=f"DEMO-{index:02d}",
                defaults={
                    "name": f"Demo item {index}",
                    "category": accessory if index % 2 else stationery,
                    "active": index != 8,
                },
            )
            product.tags.set([desk, study] if index % 2 else [study])
        transaction.on_commit(invalidate_catalogue, robust=True)
        self.stdout.write("Synthetic catalogue refreshed")
