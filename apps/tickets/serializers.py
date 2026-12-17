from rest_framework import serializers
from .models import Ticket
from .models import TicketHistory

class TicketSerializer(serializers.ModelSerializer):

    customer_name = serializers.CharField(
        source="customer.username",
        read_only=True
    )

    assigned_agent = serializers.CharField(
        source="assigned_to.username",
        read_only=True
    )


    class Meta:
        model = Ticket

        fields = [
            "id",
            "ticket_id",
            "customer",
            "customer_name",
            "assigned_to",
            "assigned_agent",
            "title",
            "description",
            "category",
            "priority",
            "status",
            "ai_response",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "ticket_id",
            "customer",
            "created_at",
            "updated_at"
        ]

class TicketHistorySerializer(serializers.ModelSerializer):

    user_name = serializers.CharField(
        source="user.username",
        read_only=True
    )

    class Meta:
        model = TicketHistory

        fields = [
            "id",
            "user_name",
            "action",
            "old_status",
            "new_status",
            "created_at"
        ]