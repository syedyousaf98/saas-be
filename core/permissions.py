from rest_framework.permissions import BasePermission


class IsTenantUser(BasePermission):
    """Allow access only if a tenant is active and user is authenticated.

    django-tenants middleware sets `request.tenant` for tenant requests.
    This ensures requests without an active tenant are rejected.
    """

    def has_permission(self, request, view):
        tenant = getattr(request, "tenant", None)
        user = getattr(request, "user", None)
        if tenant is None:
            return False
        return bool(user and user.is_authenticated)
# core/permissions.py
from rest_framework.permissions import BasePermission

class IsProjectOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user
