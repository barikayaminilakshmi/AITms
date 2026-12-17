from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from apps.faq.models import FAQ
from apps.complaint.models import Complaint
from apps.notification.models import Notification

from .models import AIConversation
from .serializers import AIConversationSerializer
from .services import get_ai_answer


# ======================================================
# Ask AI / FAQ Assistant
# ======================================================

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


        # --------------------------------------
        # Intelligent FAQ Search
        # --------------------------------------

        words = [
            word
            for word in question.lower().split()
            if len(word) > 3
        ]


        faq = None


        for item in FAQ.objects.all():

            faq_text = (
                item.question + " " + item.answer
            ).lower()


            matches = 0


            for word in words:

                if word in faq_text:
                    matches += 1


            if matches >= 2:

                faq = item
                break



        # --------------------------------------
        # FAQ Found
        # --------------------------------------

        if faq:

            answer = faq.answer



        # --------------------------------------
        # FAQ Not Found -> Gemini
        # --------------------------------------

        else:

            answer = get_ai_answer(
                question
            )



        # --------------------------------------
        # Save Conversation
        # --------------------------------------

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



# ======================================================
# AI Conversation History
# ======================================================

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



# ======================================================
# Create Complaint from AI
# ======================================================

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