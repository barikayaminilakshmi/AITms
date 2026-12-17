from django.shortcuts import render

# Create your views here.
from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView
)
from apps.common.permissions import IsAdmin
# from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

from .models import User
from .serializers import (
    UserSerializer,
    UserCreateSerializer
)


class UserListCreateAPIView(ListCreateAPIView):

    queryset = User.objects.all()

    permission_classes = [
        IsAdmin
    ]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter
    ]

    filterset_fields = [
        "role",
        "is_verified",
    ]

    search_fields = [
    "username",
    "email",
    "phone_number",
    ]

    def get_serializer_class(self):

        if self.request.method == "POST":
            return UserCreateSerializer

        return UserSerializer



class UserDetailAPIView(
    RetrieveUpdateDestroyAPIView
):

    queryset = User.objects.all()

    permission_classes = [
        IsAdmin
    ]


    def get_serializer_class(self):

        if self.request.method in [
            "PUT",
            "PATCH"
        ]:
            return UserCreateSerializer

        return UserSerializer


    def update(self, request, *args, **kwargs):

        kwargs["partial"] = True

        return super().update(
            request,
            *args,
            **kwargs
        )