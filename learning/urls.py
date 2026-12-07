"""learning marshrutlari. Har bir yo'l oxirida "/" bilan ham, "/"siz ham ishlaydi."""
from django.urls import re_path

from . import views


def route(pattern, view, name):
    return re_path(rf"^{pattern}/?$", view.as_view(), name=name)


urlpatterns = [
    route(r"me", views.MeView, "learning-me"),
    route(r"me/settings", views.SettingsView, "learning-me-settings"),
    route(r"me/notifications/unread-count", views.UnreadCountView, "learning-unread-count"),
    route(r"me/activity/week", views.ActivityWeekView, "learning-activity-week"),
    route(r"me/activity/events", views.ActivityEventsView, "learning-activity-events"),
    route(r"home", views.HomeView, "learning-home"),
    route(r"categories", views.CategoryListView, "learning-categories"),
    route(r"courses/catalog", views.CatalogView, "learning-catalog"),
    route(r"courses", views.CourseListView, "learning-courses"),
    route(r"courses/(?P<pk>\d+)", views.CourseDetailView, "learning-course-detail"),
    route(r"courses/(?P<pk>\d+)/enroll", views.EnrollView, "learning-course-enroll"),
    route(r"lessons/(?P<pk>\d+)", views.LessonDetailView, "learning-lesson-detail"),
    route(r"lessons/(?P<pk>\d+)/progress", views.LessonProgressView, "learning-lesson-progress"),
    route(r"lessons/(?P<pk>\d+)/result", views.LessonResultView, "learning-lesson-result"),
    route(r"tasks/(?P<pk>\d+)", views.TaskDetailView, "learning-task-detail"),
    route(r"tasks/(?P<pk>\d+)/attempts", views.TaskAttemptCreateView, "learning-task-attempts"),
    route(r"attempts/(?P<pk>\d+)/answers", views.AttemptAnswerView, "learning-attempt-answers"),
    route(r"attempts/(?P<pk>\d+)/reveal", views.AttemptRevealView, "learning-attempt-reveal"),
    route(r"attempts/(?P<pk>\d+)/complete", views.AttemptCompleteView, "learning-attempt-complete"),
]
