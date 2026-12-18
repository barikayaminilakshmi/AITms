from django.urls import path
from .views import (
    LoginAPIView,
    GoogleLoginAPIView,
    ProfileAPIView,
    LogoutAPIView
)

from rest_framework_simplejwt.views import (
    TokenRefreshView,
)
urlpatterns = [

    path(
        "login/",
        LoginAPIView.as_view(),
        name="login"
    ),
    path(
        "token/refresh/",
        TokenRefreshView.as_view(),
        name="token_refresh"
    ),
    path(
    "profile/",
    ProfileAPIView.as_view(),
    name="profile"
    ),

    path(
    "logout/",
    LogoutAPIView.as_view(),
    name="logout"
    ),

    path(
    "google-login/",
    GoogleLoginAPIView.as_view(),
    name="google-login"
    ),
]