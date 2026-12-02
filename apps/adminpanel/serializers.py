from rest_framework import serializers

from apps.users.models import User


class AdminUserSerializer(serializers.ModelSerializer):

    class Meta:

        model = User

        fields = [
            "id",
            "username",
            "email",
            "phone_number",
            "role",
            "is_active",
            "date_joined"
        ]

        read_only_fields = [
            "id",
            "date_joined"
        ]