from django.urls import path

from .views import (
    NotificationListAPIView,
    MarkNotificationReadAPIView,
    UnreadNotificationCountAPIView
)

urlpatterns = [

    path(
        "",
        NotificationListAPIView.as_view(),
        name="notification-list"
    ),

    path(
        "<int:notification_id>/read/",
        MarkNotificationReadAPIView.as_view(),
        name="notification.read"
    ),

    path(
    "unread-count/",
    UnreadNotificationCountAPIView.as_view(),
    name="unread-count"
    ),

]