from django.urls import path

from .views import (
    AdminUserListAPIView,
    AdminUserDetailAPIView,
    AdminUserUpdateAPIView,
    AdminUserStatusAPIView,
    AdminComplaintListAPIView,
    AdminComplaintDetailAPIView,
    AdminAssignComplaintAPIView,
    AdminUpdateComplaintStatusAPIView,
    AdminDashboardAPIView
)


urlpatterns = [

    path(
        "users/",
        AdminUserListAPIView.as_view()
    ),


    path(
        "users/<int:user_id>/",
        AdminUserDetailAPIView.as_view()
    ),
    path(
    "users/<int:user_id>/update/",
    AdminUserUpdateAPIView.as_view()
    ),

    path(
    "users/<int:user_id>/status/",
    AdminUserStatusAPIView.as_view()
    ),

   path(
    "complaints/",
    AdminComplaintListAPIView.as_view()
    ),

    path(
        "complaints/<str:ticket_id>/",
        AdminComplaintDetailAPIView.as_view()
    ),

    path(
    "complaints/<str:ticket_id>/assign/",
    AdminAssignComplaintAPIView.as_view()
    ),

    path(
    "complaints/<str:ticket_id>/status/",
    AdminUpdateComplaintStatusAPIView.as_view()
),

path(
    "dashboard/",
    AdminDashboardAPIView.as_view()
),

]