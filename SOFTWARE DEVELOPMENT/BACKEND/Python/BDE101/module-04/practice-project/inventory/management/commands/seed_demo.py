from decimal import Decimal
from django.core.management.base import BaseCommand
from inventory.models import Product

class Command(BaseCommand):
    help = "Create fictional stock records in the local practice database."

    def handle(self, *args, **options):
        for sku, name, category, quantity, price in [
            ("P001", "Notebook", "stationery", 12, "25.00"),
            ("P002", "Pen", "stationery", 5, "8.00"),
            ("P003", "USB Cable", "electronics", 0, "79.00"),
        ]:
            Product.objects.get_or_create(sku=sku, defaults={
                "name": name, "category": category, "quantity": quantity, "price": Decimal(price),
            })
        self.stdout.write("Synthetic inventory ready.")
