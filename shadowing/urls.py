"""shadowing marshrutlari (api/v1/ ostida). Har bir yo'l oxirida "/" bilan ham, "/"siz ham ishlaydi."""
from django.urls import re_path

from . import views


def route(pattern, view, name):
    return re_path(rf"^{pattern}/?$", view.as_view(), name=name)


urlpatterns = [
    route(r"shadowing/videos", views.VideoListView, "shadowing-videos"),
    route(r"shadowing/videos/(?P<pk>\d+)", views.VideoDetailView, "shadowing-video-detail"),
    route(r"shadowing/videos/(?P<pk>\d+)/progress", views.VideoProgressView, "shadowing-video-progress"),
    route(r"shadowing/sessions", views.SessionCreateView, "shadowing-sessions"),
    route(r"shadowing/sessions/(?P<pk>\d+)/events", views.SessionEventsView, "shadowing-session-events"),
    route(r"shadowing/sessions/(?P<pk>\d+)/complete", views.SessionCompleteView, "shadowing-session-complete"),
]
