from typing import ClassVar

from django.db import models


class Category(models.Model):
    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=80)


class Tag(models.Model):
    slug = models.SlugField(unique=True)
    name = models.CharField(max_length=80)

    class Meta:
        ordering: ClassVar[list[str]] = ["name", "id"]


class Product(models.Model):
    sku = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    tags = models.ManyToManyField(Tag)
    active = models.BooleanField(default=True)

    class Meta:
        indexes: ClassVar[list[models.Index]] = [models.Index(fields=["active", "id"], name="catalog_active_id_idx")]


class ReportJob(models.Model):
    key = models.SlugField(max_length=40, unique=True)
    state = models.CharField(max_length=10, default="queued")
    result = models.JSONField(null=True, default=None)
    completed_at = models.DateTimeField(null=True, default=None)
