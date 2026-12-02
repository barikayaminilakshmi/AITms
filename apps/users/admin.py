from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    model = User

    list_display = (
        "email",
        "username",
        "role",
        "is_staff",
        "is_active",
    )

    ordering = (
        "email",
    )

    fieldsets = UserAdmin.fieldsets + (
        (
            "Additional Information",
            {
                "fields": (
                    "phone_number",
                    "profile_image",
                    "role",
                    "google_id",
                    "is_verified",
                )
            }
        ),
    )