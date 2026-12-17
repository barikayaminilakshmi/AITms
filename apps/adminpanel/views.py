from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from apps.common.permissions import IsAdmin
from apps.users.models import User

from .serializers import AdminUserSerializer
from apps.notification.models import Notification
from apps.complaint.models import Complaint
from apps.complaint.serializers import ComplaintSerializer

class AdminUserListAPIView(APIView):

    permission_classes = [
        IsAdmin
    ]


    def get(self, request):

        users = User.objects.all()


        serializer = AdminUserSerializer(
            users,
            many=True
        )


        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


class AdminUserDetailAPIView(APIView):

    permission_classes = [
        IsAdmin
    ]


    def get(self, request, user_id):

        try:

            user = User.objects.get(
                id=user_id
            )


        except User.DoesNotExist:

            return Response(
                {
                    "message": "User not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        serializer = AdminUserSerializer(
            user
        )


        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

class AdminUserUpdateAPIView(APIView):

    permission_classes = [
        IsAdmin
    ]


    def patch(self, request, user_id):

        try:

            user = User.objects.get(
                id=user_id
            )


        except User.DoesNotExist:

            return Response(
                {
                    "message": "User not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        serializer = AdminUserSerializer(
            user,
            data=request.data,
            partial=True
        )


        if serializer.is_valid():

            serializer.save()


            return Response(
                {
                    "message": "User updated successfully",
                    "user": serializer.data
                },
                status=status.HTTP_200_OK
            )


        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class AdminUserStatusAPIView(APIView):

    permission_classes = [
        IsAdmin
    ]


    def patch(self, request, user_id):

        try:

            user = User.objects.get(
                id=user_id
            )


        except User.DoesNotExist:

            return Response(
                {
                    "message": "User not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        is_active = request.data.get(
            "is_active"
        )


        if is_active is None:

            return Response(
                {
                    "message": "is_active field is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        user.is_active = is_active
        user.save()


        return Response(
            {
                "message": "User status updated successfully",
                "user": {
                    "id": user.id,
                    "email": user.email,
                    "is_active": user.is_active
                }
            },
            status=status.HTTP_200_OK
        )

class AdminComplaintListAPIView(APIView):

    permission_classes = [
        IsAdmin
    ]


    def get(self, request):

        complaints = Complaint.objects.all()


        serializer = ComplaintSerializer(
            complaints,
            many=True
        )


        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


class AdminComplaintDetailAPIView(APIView):

    permission_classes = [
        IsAdmin
    ]


    def get(self, request, ticket_id):

        try:

            complaint = Complaint.objects.get(
                ticket_id=ticket_id
            )


        except Complaint.DoesNotExist:

            return Response(
                {
                    "message": "Complaint not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        serializer = ComplaintSerializer(
            complaint
        )


        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

class AdminAssignComplaintAPIView(APIView):

    permission_classes = [
        IsAdmin
    ]


    def patch(self, request, ticket_id):

        try:

            complaint = Complaint.objects.get(
                ticket_id=ticket_id
            )


        except Complaint.DoesNotExist:

            return Response(
                {
                    "message": "Complaint not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        # Check already assigned

        if complaint.assigned_agent is not None:

            return Response(
                {
                    "message": "Complaint already assigned"
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        agent_id = request.data.get(
            "agent_id"
        )


        if not agent_id:

            return Response(
                {
                    "message": "agent_id is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        try:

            agent = User.objects.get(
                id=agent_id,
                role="AGENT"
            )


        except User.DoesNotExist:

            return Response(
                {
                    "message": "Agent not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        complaint.assigned_agent = agent
        complaint.status = "ACCEPTED"
        complaint.save()

        Notification.objects.create(
        receiver=agent,
        message=f"You have been assigned complaint {complaint.ticket_id}"
        )

        return Response(
            {
                "message": "Complaint assigned successfully",
                "ticket_id": complaint.ticket_id,
                "agent": agent.email,
                "status": complaint.status
            },
            status=status.HTTP_200_OK
        )

class AdminUpdateComplaintStatusAPIView(APIView):

    permission_classes = [
        IsAdmin
    ]


    def patch(self, request, ticket_id):

        try:

            complaint = Complaint.objects.get(
                ticket_id=ticket_id
            )


        except Complaint.DoesNotExist:

            return Response(
                {
                    "message": "Complaint not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        new_status = request.data.get(
            "status"
        )


        if not new_status:

            return Response(
                {
                    "message": "status field is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        allowed_status = [
            "OPEN",
            "ACCEPTED",
            "IN_PROGRESS",
            "RESOLVED"
        ]


        if new_status not in allowed_status:

            return Response(
                {
                    "message": "Invalid status"
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        complaint.status = new_status
        complaint.save()


        return Response(
            {
                "message": "Complaint status updated successfully",
                "ticket_id": complaint.ticket_id,
                "status": complaint.status
            },
            status=status.HTTP_200_OK
        )


class AdminDashboardAPIView(APIView):

    permission_classes = [
        IsAdmin
    ]

    def get(self, request):

        data = {
            "total_users": User.objects.count(),
            "total_customers": User.objects.filter(role="CUSTOMER").count(),
            "total_agents": User.objects.filter(role="AGENT").count(),
            "total_admins": User.objects.filter(role="ADMIN").count(),

            "total_complaints": Complaint.objects.count(),
            "open_complaints": Complaint.objects.filter(status="OPEN").count(),
            "accepted_complaints": Complaint.objects.filter(status="ACCEPTED").count(),
            "in_progress_complaints": Complaint.objects.filter(status="IN_PROGRESS").count(),
            "resolved_complaints": Complaint.objects.filter(status="RESOLVED").count(),
        }

        return Response(
            data,
            status=status.HTTP_200_OK
        )