from django.contrib import admin

from .models import Complaint


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):

    list_display = [
        "id",
        "ticket_id",
        "customer",
        "assigned_agent",
        "category",
        "status",
        "created_at",
    ]

    list_filter = [
        "status",
        "category",
        "created_at",
    ]

    search_fields = [
        "ticket_id",
        "customer__email",
        "description",
    ]