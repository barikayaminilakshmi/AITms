from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenRefreshView
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
)

urlpatterns = [

    path(
        "admin/",
        admin.site.urls
    ),

    path(
        "api/auth/",
        include("apps.authentication.urls")
    ),

    path(
        "api/auth/token/refresh/",
        TokenRefreshView.as_view()
    ),

    path(
        "api/complaints/",
        include("apps.complaint.urls")
    ),

    path(
        "api/tickets/",
        include("apps.tickets.urls")
    ),

    path(
        "api/admin/",
        include("apps.adminpanel.urls")
    ),

    path(
        "api/notifications/",
        include("apps.notification.urls")
    ),

    path(
        "api/faqs/",
        include("apps.faq.urls")
    ),

    path(
        "api/ai/",
        include("apps.ai_assistant.urls")
    ),

    path(
        "api/users/",
        include("apps.users.urls")
    ),


    path(
    "api/schema/",
    SpectacularAPIView.as_view(),
    name="schema"
),

path(
    "api/docs/",
    SpectacularSwaggerView.as_view(
        url_name="schema"
    ),
    name="swagger-ui"
),
]