from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Course",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("code", models.SlugField(max_length=12, unique=True)),
                ("title", models.CharField(max_length=100)),
                ("capacity", models.PositiveIntegerField()),
                ("published", models.BooleanField(default=False)),
            ],
            options={"ordering": ["code"], "constraints": [
                models.CheckConstraint(condition=models.Q(capacity__gte=1), name="catalog_course_capacity_positive")
            ]},
        ),
        migrations.CreateModel(
            name="Student",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("student_id", models.CharField(max_length=12, unique=True)),
                ("name", models.CharField(max_length=100)),
            ],
        ),
        migrations.CreateModel(
            name="Enrolment",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("course", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to="catalog.course")),
                ("student", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to="catalog.student")),
            ],
            options={"constraints": [
                models.UniqueConstraint(fields=("student", "course"), name="catalog_unique_enrolment")
            ]},
        ),
    ]
