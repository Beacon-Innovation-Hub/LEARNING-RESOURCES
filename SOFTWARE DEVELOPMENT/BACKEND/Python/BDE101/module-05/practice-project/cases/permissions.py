from rest_framework.permissions import BasePermission, SAFE_METHODS

def can_review(user):
    return user.groups.filter(name="case-reviewers").exists()

class OwnerWritePermission(BasePermission):
    def has_object_permission(self, request, view, obj):
        if obj.owner_id == request.user.pk:
            return True
        return request.method in SAFE_METHODS and can_review(request.user)
