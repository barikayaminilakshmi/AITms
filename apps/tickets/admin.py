from django.contrib import admin
from .models import Ticket


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):

    list_display = (
        "ticket_id",
        "customer",
        "status",
        "priority",
        "created_at",
    )

    search_fields = (
        "ticket_id",
        "title",
        "customer__email",
    )

    list_filter = (
        "status",
        "priority",
    )