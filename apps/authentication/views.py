from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions

from .serializers import LoginSerializer,ProfileSerializer,LogoutSerializer
from .services import AuthService

from google.oauth2 import id_token
from google.auth.transport import requests

from django.conf import settings

from apps.users.models import User

from .serializers import (
    LoginSerializer,
    ProfileSerializer,
    LogoutSerializer,
    GoogleLoginSerializer
)

from .services import AuthService

class LoginAPIView(APIView):
    """
    User login API
    """

    permission_classes = [
        permissions.AllowAny
    ]


    def post(self, request):
        print("REQUEST DATA:", request.data)
        serializer = LoginSerializer(
            data=request.data
        )


        serializer.is_valid(
            raise_exception=True
        )


        email = serializer.validated_data["email"]

        password = serializer.validated_data["password"]


        result = AuthService.login(
            email=email,
            password=password
        )


        if not result:
            return Response(
                {
                    "message": "Invalid email or password"
                },
                status=status.HTTP_401_UNAUTHORIZED
            )


        user = result["user"]


        return Response(
            {
                "message": "Login successful",

                "access": result["access"],

                "refresh": result["refresh"],

                "user": {
                    "id": user.id,
                    "email": user.email,
                    "role": user.role,
                }
            },
            status=status.HTTP_200_OK
        )


class GoogleLoginAPIView(APIView):
    """
    Google Login API
    """

    permission_classes = [
        permissions.AllowAny
    ]


    def post(self, request):

        serializer = GoogleLoginSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )


        google_token = serializer.validated_data["id_token"]


        try:

            google_user = id_token.verify_oauth2_token(
                google_token,
                requests.Request()
            )


        except Exception:

            return Response(
                {
                    "message": "Invalid Google token"
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        email = google_user.get(
            "email"
        )

        google_id = google_user.get(
            "sub"
        )


        if not email:

            return Response(
                {
                    "message": "Google account email not found"
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        user, created = User.objects.get_or_create(
            email=email,
            defaults={
                "username": email.split("@")[0],
                "google_id": google_id,
                "role": "CUSTOMER",
                "is_verified": True
            }
        )


        if not user.google_id:

            user.google_id = google_id
            user.is_verified = True
            user.save()


        tokens = AuthService.generate_tokens(
            user
        )


        return Response(
            {
                "message": "Google login successful",

                "access": tokens["access"],

                "refresh": tokens["refresh"],

                "user": {
                    "id": user.id,
                    "email": user.email,
                    "role": user.role
                }
            },
            status=status.HTTP_200_OK
        )
    
class ProfileAPIView(APIView):
    """
    Logged-in user profile API
    """

    permission_classes = [
        permissions.IsAuthenticated
    ]


    def get(self, request):

        user = request.user


        serializer = ProfileSerializer(
            user
        )


        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )



    def patch(self, request):

        user = request.user


        serializer = ProfileSerializer(
            user,
            data=request.data,
            partial=True
        )


        serializer.is_valid(
            raise_exception=True
        )


        serializer.save()


        return Response(
            {
                "message": "Profile updated successfully",
                "profile": serializer.data
            },
            status=status.HTTP_200_OK
        )

class LogoutAPIView(APIView):
    """
    Logout API - Blacklist refresh token
    """

    permission_classes = [
        permissions.IsAuthenticated
    ]


    def post(self, request):

        serializer = LogoutSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )


        serializer.save()


        return Response(
            {
                "message": "Logout successful"
            },
            status=status.HTTP_200_OK
        )