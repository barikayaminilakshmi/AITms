from django.urls import path

from .views import (
    AskAIAPIView,
    AIConversationHistoryAPIView,
    AICreateComplaintAPIView
)

urlpatterns = [

    path(
        "ask/",
        AskAIAPIView.as_view(),
        name="ask-ai"
    ),

    path(
    "history/",
    AIConversationHistoryAPIView.as_view(),
    name="ai-history"
),

path(
    "create-complaint/",
    AICreateComplaintAPIView.as_view(),
    name="ai-create-complaint"
),

]