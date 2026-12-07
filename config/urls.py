from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path, re_path

from speaking.views import protected_media

admin.site.site_header = "Speaking AI boshqaruvi"
admin.site.site_title = "Speaking AI"
admin.site.index_title = "Boshqaruv paneli"


def healthz(request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("admin/", admin.site.urls),
    path("healthz", healthz),
    path("api/v1/auth/", include("accounts.urls")),
    path("api/v1/speaking/", include("speaking.urls")),
    path("api/v1/", include("learning.urls")),
    path("api/v1/", include("vocab.urls")),
    path("api/v1/", include("shadowing.urls")),
    re_path(r"^media/(?P<path>.+)$", protected_media, name="protected-media"),
]
