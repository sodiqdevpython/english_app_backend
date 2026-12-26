from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path, re_path

from accounts import pages
from dashboard.views import spa
from speaking.views import protected_media

admin.site.site_header = "ShoxAcademy boshqaruvi"
admin.site.site_title = "ShoxAcademy"
admin.site.index_title = "Boshqaruv paneli"


def healthz(request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("admin/", admin.site.urls),
    path("healthz", healthz),
    # Ochiq sahifalar: Google Play ikkalasining manzilini so'raydi
    path("privacy/", pages.privacy, name="privacy"),
    path("delete-account/", pages.delete_account, name="delete-account"),
    path("api/v1/auth/", include("accounts.urls")),
    path("api/v1/dashboard/", include("dashboard.urls")),
    path("api/v1/speaking/", include("speaking.urls")),
    path("api/v1/", include("learning.urls")),
    path("api/v1/", include("vocab.urls")),
    path("api/v1/", include("shadowing.urls")),
    # Boshqaruv paneli (frontend/)
    path("dashboard/", spa, name="dashboard"),
    path("dashboard/<path:path>", spa),
    re_path(r"^media/(?P<path>.+)$", protected_media, name="protected-media"),
]
