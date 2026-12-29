from collections.abc import Mapping
from rest_framework import serializers
from .models import Case

class CaseSerializer(serializers.ModelSerializer):
    title = serializers.CharField(min_length=3, max_length=80, trim_whitespace=True)
    summary = serializers.CharField(min_length=3, max_length=240, trim_whitespace=True)
    owner_id = serializers.IntegerField(read_only=True)

    class Meta:
        model = Case
        fields = ["id", "title", "summary", "owner_id", "created_at"]
        read_only_fields = ["id", "owner_id", "created_at"]

    def to_internal_value(self, data):
        if isinstance(data, Mapping) and set(data) - {"title", "summary"}:
            raise serializers.ValidationError({"detail": "Only title and summary may be supplied."})
        return super().to_internal_value(data)
