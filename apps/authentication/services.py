from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class AuthService:


    @staticmethod
    def generate_tokens(user):

        refresh = RefreshToken.for_user(user)

        return {
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        }


    @staticmethod
    def login(email, password):

        user = authenticate(
            username=email,
            password=password
        )


        if not user:
            return None


        tokens = AuthService.generate_tokens(user)


        return {
            "user": user,
            **tokens
        }