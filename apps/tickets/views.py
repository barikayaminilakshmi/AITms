from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateAPIView
)

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from apps.notification.models import Notification
from .ticket_history import create_ticket_history

from .models import (
    Ticket,
    TicketHistory
)

from .serializers import (
    TicketSerializer,
    TicketHistorySerializer
)

from apps.common.permissions import (
    IsAdmin,
    IsAgent
)


# ======================================================
# Ticket List + Create
# ======================================================

class TicketListCreateAPIView(ListCreateAPIView):

    serializer_class = TicketSerializer

    permission_classes = [
        IsAuthenticated
    ]


    filter_backends = [
        DjangoFilterBackend,
        SearchFilter
    ]


    filterset_fields = [
        "status",
        "priority",
        "category",
    ]


    search_fields = [
        "ticket_id",
        "title",
        "description",
        "category",
    ]


    def get_queryset(self):

        user = self.request.user


        if user.role == "CUSTOMER":

            return Ticket.objects.filter(
                customer=user
            )


        if user.role == "AGENT":

            return Ticket.objects.filter(
                assigned_to=user
            )


        return Ticket.objects.all()



    # Clean response after ticket creation

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )


        ticket = serializer.save(
            customer=request.user
        )


        create_ticket_history(
            ticket=ticket,
            user=request.user,
            action="Ticket Created"
        )

        Notification.objects.create(
           receiver=request.user,
           message=f"Your ticket {ticket.ticket_id} has been created successfully"
        )
        return Response(
            {
                "message": "Ticket created successfully",
                "ticket_id": ticket.ticket_id,
                "status": ticket.status
            },
            status=status.HTTP_201_CREATED
        )



# ======================================================
# Ticket Detail
# ======================================================

class TicketDetailAPIView(RetrieveUpdateAPIView):

    serializer_class = TicketSerializer

    permission_classes = [
        IsAuthenticated
    ]


    def get_queryset(self):

        user = self.request.user


        if user.role == "CUSTOMER":

            return Ticket.objects.filter(
                customer=user
            )


        if user.role == "AGENT":

            return Ticket.objects.filter(
                assigned_to=user
            )


        if user.role == "ADMIN":

            return Ticket.objects.all()



# ======================================================
# Assign Ticket
# ======================================================

class AssignTicketAPIView(APIView):

    permission_classes = [
        IsAdmin
    ]


    def patch(self, request, pk):

        try:

            ticket = Ticket.objects.get(
                id=pk
            )


        except Ticket.DoesNotExist:

            return Response(
                {
                    "error": "Ticket not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )



        assigned_agent = request.data.get(
            "assigned_to"
        )
        if not assigned_agent:
            return Response(
        {
            "error": "Agent id is required"
        },
        status=status.HTTP_400_BAD_REQUEST
        )

        ticket.assigned_to_id = assigned_agent

        ticket.save()



        create_ticket_history(
            ticket=ticket,
            user=request.user,
            action=f"Ticket assigned to {ticket.assigned_to.username}"
        )

        Notification.objects.create(
           receiver=ticket.assigned_to,
           message=f"Ticket {ticket.ticket_id} has been assigned to you"
        )

        return Response(
            {
                "message": "Ticket assigned successfully",
                "ticket_id": ticket.ticket_id,
                "assigned_to": ticket.assigned_to.username
            },
            status=status.HTTP_200_OK
        )



# ======================================================
# Update Ticket Status
# ======================================================

class UpdateTicketStatusAPIView(APIView):

    permission_classes = [
        IsAgent | IsAdmin
    ]


    def patch(self, request, pk):

        try:

            ticket = Ticket.objects.get(
                id=pk
            )


        except Ticket.DoesNotExist:

            return Response(
                {
                    "error": "Ticket not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )



        new_status = request.data.get(
            "status"
        )


        allowed_status = [
            "OPEN",
            "IN_PROGRESS",
            "RESOLVED",
            "CLOSED"
        ]



        if new_status not in allowed_status:

            return Response(
                {
                    "error": "Invalid status"
                },
                status=status.HTTP_400_BAD_REQUEST
            )



        old_status = ticket.status


        ticket.status = new_status

        ticket.save()



        create_ticket_history(
            ticket=ticket,
            user=request.user,
            action="Ticket status changed",
            old_status=old_status,
            new_status=new_status
        )

        Notification.objects.create(
           receiver=ticket.customer,
           message=f"Your ticket {ticket.ticket_id} status changed to {ticket.status}"
        )

        return Response(
            {
                "message": "Ticket status updated successfully",
                "ticket_id": ticket.ticket_id,
                "status": ticket.status
            },
            status=status.HTTP_200_OK
        )



# ======================================================
# Ticket History
# ======================================================

class TicketHistoryAPIView(APIView):

    permission_classes = [
        IsAuthenticated
    ]


    def get(self, request, pk):

        history = TicketHistory.objects.filter(
            ticket_id=pk
        ).order_by(
            "created_at"
        )


        serializer = TicketHistorySerializer(
            history,
            many=True
        )


        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )