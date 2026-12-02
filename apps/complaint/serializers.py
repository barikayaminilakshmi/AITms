from rest_framework import serializers
from .models import Complaint


class ComplaintSerializer(serializers.ModelSerializer):

    assigned_agent = serializers.StringRelatedField(
        read_only=True
    )

    class Meta:
        model = Complaint

        fields = [
            "id",
            "ticket_id",
            "category",
            "description",
            "status",
            "assigned_agent",
            "created_at"
        ]

        read_only_fields = [
            "id",
            "ticket_id",
            "status",
            "assigned_agent",
            "created_at"
        ]
    def __str__(self):
     return self.ticket_id


class ComplaintStatusSerializer(serializers.ModelSerializer):

    class Meta:
        model = Complaint

        fields = [
            "status"
        ]