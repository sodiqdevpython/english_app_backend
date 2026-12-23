from django.urls import path

from . import views

urlpatterns = [
    path("topics/", views.TopicListView.as_view(), name="topics"),
    path("practice-topics/", views.PracticeTopicListView.as_view(), name="practice-topics"),
    path("conversations/", views.ConversationListCreateView.as_view(), name="conversations"),
    path("conversations/<int:pk>/", views.ConversationDetailView.as_view(), name="conversation-detail"),
    path("conversations/<int:pk>/turns/", views.TurnCreateView.as_view(), name="conversation-turns"),
    path("conversations/<int:pk>/finish/", views.ConversationFinishView.as_view(), name="conversation-finish"),
    path("conversations/<int:pk>/retry/", views.ConversationRetryView.as_view(), name="conversation-retry"),
    path("conversations/<int:pk>/next-part/", views.ConversationNextPartView.as_view(),
         name="conversation-next-part"),
    path("conversations/<int:pk>/report/", views.ReportView.as_view(), name="conversation-report"),
    path("devices/", views.DeviceView.as_view(), name="devices"),
    path("live-token/", views.LiveTokenView.as_view(), name="live-token"),
]
