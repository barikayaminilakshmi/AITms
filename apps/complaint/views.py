from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.generics import ListAPIView
from rest_framework.filters import SearchFilter

from apps.common.permissions import (
    IsCustomer,
    IsAgent,
    IsAdmin
)

from apps.notification.models import Notification

from .serializers import (
    ComplaintSerializer,
    ComplaintStatusSerializer
)

from .models import Complaint


# ======================================================
# Customer Create Complaint
# ======================================================

class CreateComplaintAPIView(APIView):

    permission_classes = [
        IsCustomer
    ]

    def post(self, request):

        serializer = ComplaintSerializer(
            data=request.data
        )

        if serializer.is_valid():

            complaint = serializer.save(
                customer=request.user
            )

            Notification.objects.create(
                receiver=request.user,
                message=f"Your complaint {complaint.ticket_id} has been raised successfully"
            )

            return Response(
                {
                    "message": "Complaint raised successfully",
                    "ticket_id": complaint.ticket_id,
                    "status": complaint.status
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# ======================================================
# Agent Accept Complaint
# ======================================================

class AcceptComplaintAPIView(APIView):

    permission_classes = [
        IsAgent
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

        # Already assigned check

        if complaint.assigned_agent is not None:

            return Response(
                {
                    "message": "Complaint already assigned to an agent"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # Status check

        if complaint.status != "OPEN":

            return Response(
                {
                    "message": "Only OPEN complaints can be accepted"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        complaint.assigned_agent = request.user
        complaint.status = "ACCEPTED"
        complaint.save()

        Notification.objects.create(
            receiver=complaint.customer,
            message=f"Your complaint {complaint.ticket_id} has been accepted by {request.user.username}"
        )

        return Response(
            {
                "message": "Complaint accepted successfully",
                "ticket_id": complaint.ticket_id,
                "status": complaint.status,
                "agent": request.user.username
            },
            status=status.HTTP_200_OK
        )


# ======================================================
# Agent View Open Complaints
# ======================================================

class AgentComplaintListAPIView(ListAPIView):

    permission_classes = [
        IsAgent
    ]

    serializer_class = ComplaintSerializer


    filter_backends = [
        DjangoFilterBackend,
        SearchFilter
    ]


    filterset_fields = [
        "status",
        "category",
    ]


    search_fields = [
        "ticket_id",
        "description",
        "category",
    ]


    def get_queryset(self):

        return Complaint.objects.filter(
            status="OPEN"
        )

# ======================================================
# Agent Update Complaint Status
# ======================================================

class UpdateComplaintStatusAPIView(APIView):

    permission_classes = [
        IsAgent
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


        # Only assigned agent can update

        if complaint.assigned_agent != request.user:

            return Response(
                {
                    "message": "You are not assigned to this complaint"
                },
                status=status.HTTP_403_FORBIDDEN
            )


        current_status = complaint.status
        new_status = request.data.get("status")


        allowed_transitions = {

            "OPEN": [
                "ACCEPTED"
            ],

            "ACCEPTED": [
                "IN_PROGRESS"
            ],

            "IN_PROGRESS": [
                "RESOLVED"
            ],

            "RESOLVED": []

        }


        if new_status not in allowed_transitions.get(current_status, []):

            return Response(
                {
                    "message": f"Cannot change status from {current_status} to {new_status}"
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        serializer = ComplaintStatusSerializer(
            complaint,
            data=request.data,
            partial=True
        )


        if serializer.is_valid():

            serializer.save()


            # Customer notification after status update

            Notification.objects.create(
                receiver=complaint.customer,
                message=f"Your complaint {complaint.ticket_id} status changed to {complaint.status}"
            )


            return Response(
                {
                    "message": "Complaint status updated successfully",
                    "ticket_id": complaint.ticket_id,
                    "status": complaint.status
                },
                status=status.HTTP_200_OK
            )
        


        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )



# ======================================================
# Customer View All Complaints
# ======================================================

class CustomerComplaintListAPIView(APIView):

    permission_classes = [
        IsCustomer
    ]

    def get(self, request):

        complaints = Complaint.objects.filter(
            customer=request.user
        )


        paginator = PageNumberPagination()

        paginator.page_size = 10

        paginated_complaints = paginator.paginate_queryset(
          complaints,
          request
)

        serializer = ComplaintSerializer(
            paginated_complaints,
            many=True
)

        return paginator.get_paginated_response(
          serializer.data
)



# ======================================================
# Customer View Single Complaint
# ======================================================

class CustomerComplaintDetailAPIView(APIView):

    permission_classes = [
        IsCustomer
    ]

    def get(self, request, ticket_id):

        try:

            complaint = Complaint.objects.get(
                ticket_id=ticket_id,
                customer=request.user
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