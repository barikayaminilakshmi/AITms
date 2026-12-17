from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from apps.common.permissions import (
    IsCustomer,
    IsAgent,
    IsAdmin
)

from .models import Notification
from .serializers import NotificationSerializer


class NotificationListAPIView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        
        notifications = Notification.objects.filter(
            receiver=request.user
        ).order_by("-created_at")


        serializer = NotificationSerializer(
            notifications,
            many=True
        )


        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

# Mark Notification As Read

class MarkNotificationReadAPIView(APIView):

    permission_classes = [
        IsAuthenticated
    ]


    def patch(self, request, notification_id):

        try:

            notification = Notification.objects.get(
                id=notification_id,
                receiver=request.user
            )


        except Notification.DoesNotExist:

            return Response(
                {
                    "message": "Notification not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        notification.is_read = True
        notification.save()


        return Response(
            {
                "message": "Notification marked as read",
                "notification_id": notification.id,
                "is_read": notification.is_read
            },
            status=status.HTTP_200_OK
        )

# class NotificationReadAPIView(APIView):
#     permission_classes = [
#         IsAuthenticated
#     ]
#     def patch(self, request, notification_id):

#         try:

#             notification = Notification.objects.get(
#                 id=notification_id,
#                 receiver=request.user
#             )


#         except Notification.DoesNotExist:

#             return Response(
#                 {
#                     "message": "Notification not found"
#                 },
#                 status=status.HTTP_404_NOT_FOUND
#             )


#         notification.is_read = True
#         notification.save()


#         return Response(
#             {
#                 "message": "Notification marked as read"
#             },
#             status=status.HTTP_200_OK
#         )

#   # Unread Notification Count

class UnreadNotificationCountAPIView(APIView):

    permission_classes = [
        IsAuthenticated
    ]


    def get(self, request):

        count = Notification.objects.filter(
            receiver=request.user,
            is_read=False
        ).count()


        return Response(
            {
                "unread_count": count
            },
            status=status.HTTP_200_OK
        )  