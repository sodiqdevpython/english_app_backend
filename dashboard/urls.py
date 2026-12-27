from django.urls import path

from . import crud, messages, users, views

urlpatterns = [
    path("login/", views.LoginView.as_view()),
    path("me/", views.MeView.as_view()),
    path("overview/", views.OverviewView.as_view()),
    path("speaking/", views.SpeakingView.as_view()),
    path("speaking/leaders/", views.LeadersView.as_view()),
    path("messages/", messages.ThreadListView.as_view()),
    path("messages/unread/", messages.UnreadView.as_view()),
    path("messages/broadcast/", messages.BroadcastView.as_view()),
    path("costs/", views.CostsView.as_view()),
    path("activity/", views.ActivityView.as_view()),
    path("search/", views.SearchView.as_view()),
    path("conversations/<int:pk>/", views.ConversationView.as_view()),
    path("turns/<int:pk>/audio/", views.TurnAudioView.as_view()),
    path("users/", users.UserListView.as_view()),
    path("users/export/", users.UserExportView.as_view()),
    path("users/options/", users.UserOptionsView.as_view()),
    path("users/<int:pk>/", users.UserDetailView.as_view()),
    path("users/<int:pk>/speaking/", users.UserSpeakingView.as_view()),
    path("users/<int:pk>/messages/", messages.UserMessagesView.as_view()),
    path("users/<int:pk>/messages/read/", messages.UserMessagesReadView.as_view()),
    path("resources/", crud.ResourceIndexView.as_view()),
    path("resources/<str:key>/", crud.ResourceListView.as_view()),
    path("resources/<str:key>/meta/", crud.ResourceMetaView.as_view()),
    path("resources/<str:key>/options/", crud.ResourceOptionsView.as_view()),
    path("resources/<str:key>/chart/", crud.ResourceChartView.as_view()),
    path("resources/<str:key>/export/", crud.ResourceExportView.as_view()),
    path("resources/<str:key>/actions/", crud.ResourceActionView.as_view()),
    path("resources/<str:key>/<int:pk>/", crud.ResourceDetailView.as_view()),
]
