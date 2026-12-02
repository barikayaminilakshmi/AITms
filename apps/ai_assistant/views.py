from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from apps.faq.models import FAQ

from .models import AIConversation
from .serializers import AIConversationSerializer
from apps.complaint.models import Complaint
from apps.notification.models import Notification


class AskAIAPIView(APIView):

    permission_classes = [
        IsAuthenticated
    ]


    def post(self, request):

        question = request.data.get(
            "question"
        )


        if not question:

            return Response(
                {
                    "message": "Question is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        faq = FAQ.objects.filter(
            question__icontains=question
        ).first()


        if faq:

            answer = faq.answer


            conversation = AIConversation.objects.create(

                customer=request.user,

                question=question,

                answer=answer
            )


            serializer = AIConversationSerializer(
                conversation
            )


            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )


        else:

            return Response(
                {
                    "message": "I couldn't find a solution. Would you like to raise a complaint?"
                },
                status=status.HTTP_200_OK
            )
    
class AIConversationHistoryAPIView(APIView):

    permission_classes = [
        IsAuthenticated
    ]


    def get(self, request):

        conversations = AIConversation.objects.filter(
            customer=request.user
        ).order_by(
            "-created_at"
        )


        serializer = AIConversationSerializer(
            conversations,
            many=True
        )


        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


class AICreateComplaintAPIView(APIView):

    permission_classes = [
        IsAuthenticated
    ]


    def post(self, request):

        question = request.data.get(
            "question"
        )


        category = request.data.get(
            "category"
        )


        if not question or not category:

            return Response(
                {
                    "message": "question and category are required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        complaint = Complaint.objects.create(

            customer=request.user,

            category=category,

            description=question
        )


        Notification.objects.create(

            receiver=request.user,

            message=f"Your complaint {complaint.ticket_id} has been raised successfully"
        )


        return Response(
            {
                "message": "Complaint created successfully",
                "ticket_id": complaint.ticket_id,
                "status": complaint.status
            },
            status=status.HTTP_201_CREATED
        )