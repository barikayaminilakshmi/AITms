from rest_framework import serializers
from apps.users.models import User
from rest_framework_simplejwt.tokens import RefreshToken

class LoginSerializer(serializers.Serializer):
    """
    Serializer for user login.
    """

    email = serializers.EmailField(
        required=True,
        help_text="Registered email address"
    )

    password = serializers.CharField(
        required=True,
        write_only=True,
        style={"input_type": "password"},
        help_text="User password"
    )

class GoogleLoginSerializer(serializers.Serializer):
    """
    Serializer for Google Login.
    """

    id_token = serializers.CharField(
        required=True
    )

class ProfileSerializer(serializers.ModelSerializer):
    """
    Serializer for logged-in user profile.
    """

    class Meta:
        model = User

        fields = [
            "id",
            "username",
            "email",
            "phone_number",
            "role",
            "is_verified",
            "profile_image",
        ]

        read_only_fields = [
            "id",
            "email",
            "role",
            "is_verified",
        ]


class LogoutSerializer(serializers.Serializer):
    """
    Serializer for user logout.
    """

    refresh = serializers.CharField(
        required=True
    )


    def validate(self, attrs):

        self.token = attrs["refresh"]

        return attrs


    def save(self, **kwargs):

        refresh_token = RefreshToken(
            self.token
        )

        refresh_token.blacklist()