from django.urls import path

from .views import (
    TicketListCreateAPIView,
    TicketDetailAPIView,
    AssignTicketAPIView,
    UpdateTicketStatusAPIView,
     TicketHistoryAPIView
)


urlpatterns = [

    path(
        "",
        TicketListCreateAPIView.as_view(),
        name="tickets"
    ),

    path(
        "<int:pk>/",
        TicketDetailAPIView.as_view(),
        name="ticket-detail"
    ),

    path(
    "<int:pk>/assign/",
    AssignTicketAPIView.as_view(),
    name="assign-ticket"
    ),

    path(
    "<int:pk>/status/",
    UpdateTicketStatusAPIView.as_view(),
    name="update-status"
    ),

    path(
    "<int:pk>/history/",
    TicketHistoryAPIView.as_view(),
    name="ticket-history"
),

]