"""Panelga faqat xodimlar (is_staff) kiradi; ichkarida Django'ning odatiy model ruxsatlari amal qiladi."""
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated


class IsStaff(IsAuthenticated):
    def has_permission(self, request, view):
        return super().has_permission(request, view) and bool(request.user.is_staff)


def can(user, action, model) -> bool:
    """action: view | add | change | delete"""
    meta = model._meta
    if user.has_perm(f"{meta.app_label}.{action}_{meta.model_name}"):
        return True
    return action == "view" and user.has_perm(f"{meta.app_label}.change_{meta.model_name}")


def require(user, action, *models):
    for model in models:
        if not can(user, action, model):
            raise PermissionDenied
