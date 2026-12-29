from django.core.management.base import BaseCommand
from django.db import transaction

from inventory.models import Item


class Command(BaseCommand):
    help = "Create three fictional inventory items if missing; do not overwrite records."

    @transaction.atomic
    def handle(self, *args, **options):
        for sku, name, stock in (
            ("DEMO-01", "Notebook", 12),
            ("DEMO-02", "Cable", 8),
            ("DEMO-03", "Pencil", 20),
        ):
            Item.objects.get_or_create(sku=sku, defaults={"name": name, "stock": stock})
        self.stdout.write("Synthetic inventory seeded")
