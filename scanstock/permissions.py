from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.role == 'owner'

class IsEmployeeOrOwner(permissions.BasePermission):
    # Pour les mouvements : propriétaire et employé peuvent créer
    def has_permission(self, request, view):
        return request.user.role in ['owner', 'employee']