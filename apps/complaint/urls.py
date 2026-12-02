from django.urls import path
from .views import (
    CreateComplaintAPIView,
    AcceptComplaintAPIView,
    AgentComplaintListAPIView,
    UpdateComplaintStatusAPIView,
    CustomerComplaintListAPIView,
    CustomerComplaintDetailAPIView

)

urlpatterns = [

    path(
        "create/",
        CreateComplaintAPIView.as_view()
    ),

    path(
        "agent/list/",
        AgentComplaintListAPIView.as_view()
    ),

    path(
        "my/",
        CustomerComplaintListAPIView.as_view()
    ),

    path(
        "<str:ticket_id>/accept/",
        AcceptComplaintAPIView.as_view()
    ),

    path(
        "<str:ticket_id>/status/",
        UpdateComplaintStatusAPIView.as_view()
    ),

    path(
        "<str:ticket_id>/",
        CustomerComplaintDetailAPIView.as_view()
    ),

]