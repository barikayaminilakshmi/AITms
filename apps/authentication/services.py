from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class AuthService:

    @staticmethod
    def login(email, password):

        print("EMAIL:", email)
        print("PASSWORD:", password)

        user = authenticate(
            username=email,
            password=password
        )

        print("USER:", user)

        if not user:
            return None

        refresh = RefreshToken.for_user(user)

        return {
            "user": user,
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        }