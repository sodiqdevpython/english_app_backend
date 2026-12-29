from django.urls import path

from . import views

urlpatterns = [
    path("dictionary/search", views.DictionarySearchView.as_view(), name="vocab-search"),
    path("dictionary/words", views.DictionaryWordsView.as_view(), name="vocab-dictionary-words"),
    path("dictionary/bands", views.DictionaryBandsView.as_view(), name="vocab-dictionary-bands"),
    path("dictionary/disambiguate", views.DisambiguateView.as_view(), name="vocab-disambiguate"),
    path("dictionary/generate", views.GenerateView.as_view(), name="vocab-generate"),
    path("dictionary/generate/<int:job_id>", views.GenerateJobView.as_view(), name="vocab-generate-job"),
    path("me/recent-searches", views.RecentSearchesView.as_view(), name="vocab-recent"),
    path("me/words", views.MyWordsView.as_view(), name="vocab-words"),
    path("me/words/summary", views.MyWordsSummaryView.as_view(), name="vocab-words-summary"),
    path("me/words/<int:pk>", views.MyWordDetailView.as_view(), name="vocab-word-detail"),
    path("senses/<int:pk>", views.SenseDetailView.as_view(), name="vocab-sense"),
    path("reviews/sessions", views.SessionCreateView.as_view(), name="vocab-session-create"),
    path("reviews/sessions/<int:pk>", views.SessionDetailView.as_view(), name="vocab-session"),
    path("reviews/sessions/<int:pk>/steps/<int:step_id>/result", views.StepResultView.as_view(),
         name="vocab-step-result"),
    path("reviews/sessions/<int:pk>/complete", views.SessionCompleteView.as_view(), name="vocab-session-complete"),
    path("reviews/steps/<int:step_id>/check", views.StepCheckView.as_view(), name="vocab-step-check"),
    path("stories/<int:pk>", views.StoryDetailView.as_view(), name="vocab-story"),
    path("speech/transcribe", views.SpeechTranscribeView.as_view(), name="vocab-transcribe"),
]
