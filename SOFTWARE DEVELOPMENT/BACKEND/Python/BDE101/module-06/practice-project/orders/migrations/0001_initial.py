from decimal import Decimal

from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(
            name="Product",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("sku", models.SlugField(max_length=16, unique=True)),
                ("unit_price", models.DecimalField(decimal_places=2, max_digits=9)),
                ("active", models.BooleanField(default=True)),
            ],
            options={"constraints": [
                models.CheckConstraint(condition=models.Q(unit_price__gte=Decimal("0.01")), name="product_positive_price"),
            ]},
        ),
        migrations.CreateModel(
            name="Order",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("quantity", models.PositiveIntegerField()),
                ("unit_price", models.DecimalField(decimal_places=2, max_digits=9)),
                ("total", models.DecimalField(decimal_places=2, max_digits=12)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("owner", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to=settings.AUTH_USER_MODEL)),
                ("product", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to="orders.product")),
            ],
            options={"ordering": ["id"], "constraints": [
                models.CheckConstraint(condition=models.Q(quantity__gte=1, quantity__lte=50), name="order_quantity_range"),
                models.CheckConstraint(condition=models.Q(unit_price__gte=Decimal("0.01")), name="order_positive_price"),
                models.CheckConstraint(condition=models.Q(total__gte=0), name="order_nonnegative_total"),
            ]},
        ),
        migrations.CreateModel(
            name="OrderEvent",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("kind", models.CharField(default="created", max_length=20)),
                ("order", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="creation_event", to="orders.order")),
            ],
        ),
    ]
