from rest_framework import permissions


class IsItemOwnerOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow owners of an item to edit it.
    """

    def has_permission(self, request, view):
        # Allow authenticated users to view list and create items
        if request.user and request.user.is_authenticated:
            return True
        # Allow read-only access for unauthenticated users
        return request.method in permissions.SAFE_METHODS

    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any request,
        # so we'll always allow GET requests.
        if request.method in permissions.SAFE_METHODS:
            return True

        # Write permissions are only allowed to the owner of the item.
        return obj.created_by == request.user