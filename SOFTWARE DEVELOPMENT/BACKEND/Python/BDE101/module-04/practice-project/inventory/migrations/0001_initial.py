from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Product",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("sku", models.SlugField(max_length=16, unique=True)),
                ("name", models.CharField(max_length=100)),
                ("category", models.CharField(max_length=40)),
                ("quantity", models.PositiveIntegerField()),
                ("price", models.DecimalField(decimal_places=2, max_digits=10)),
            ],
            options={"ordering": ["sku"], "constraints": [
                models.CheckConstraint(condition=models.Q(quantity__gte=0), name="inventory_quantity_nonnegative"),
                models.CheckConstraint(condition=models.Q(price__gte=0), name="inventory_price_nonnegative"),
            ]},
        ),
    ]
