from rest_framework import permissions

class IsOwner(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'owner'
    
class IsSameOrganization(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.organization == request.user.organization