from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from apps.common.permissions import IsAdmin
from django.db.models import Q
from .models import FAQ
from .serializers import FAQSerializer


class AdminCreateFAQAPIView(APIView):

    permission_classes = [
        IsAdmin
    ]


    def post(self, request):

        serializer = FAQSerializer(
            data=request.data
        )


        if serializer.is_valid():

            serializer.save()

            return Response(
                {
                    "message": "FAQ created successfully",
                    "faq": serializer.data
                },
                status=status.HTTP_201_CREATED
            )


        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class AdminFAQListAPIView(APIView):

    permission_classes = [
        IsAdmin
    ]


    def get(self, request):

        faqs = FAQ.objects.all()


        serializer = FAQSerializer(
            faqs,
            many=True
        )


        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


class AdminFAQDetailAPIView(APIView):

    permission_classes = [
        IsAdmin
    ]


    def get(self, request, faq_id):

        try:

            faq = FAQ.objects.get(
                id=faq_id
            )


        except FAQ.DoesNotExist:

            return Response(
                {
                    "message": "FAQ not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        serializer = FAQSerializer(
            faq
        )


        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

class AdminFAQUpdateAPIView(APIView):

    permission_classes = [
        IsAdmin
    ]


    def patch(self, request, faq_id):

        try:

            faq = FAQ.objects.get(
                id=faq_id
            )


        except FAQ.DoesNotExist:

            return Response(
                {
                    "message": "FAQ not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        serializer = FAQSerializer(
            faq,
            data=request.data,
            partial=True
        )


        if serializer.is_valid():

            serializer.save()


            return Response(
                {
                    "message": "FAQ updated successfully",
                    "faq": serializer.data
                },
                status=status.HTTP_200_OK
            )


        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class AdminFAQDeleteAPIView(APIView):

    permission_classes = [
        IsAdmin
    ]


    def delete(self, request, faq_id):

        try:

            faq = FAQ.objects.get(
                id=faq_id
            )


        except FAQ.DoesNotExist:

            return Response(
                {
                    "message": "FAQ not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        faq.delete()


        return Response(
            {
                "message": "FAQ deleted successfully"
            },
            status=status.HTTP_200_OK
        )

class CustomerFAQListAPIView(APIView):

    permission_classes = [
        IsAuthenticated
    ]


    def get(self, request):

        faqs = FAQ.objects.all()


        serializer = FAQSerializer(
            faqs,
            many=True
        )


        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


class CustomerFAQDetailAPIView(APIView):

    permission_classes = [
        IsAuthenticated
    ]


    def get(self, request, faq_id):

        try:

            faq = FAQ.objects.get(
                id=faq_id
            )

        except FAQ.DoesNotExist:

            return Response(
                {
                    "message": "FAQ not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )


        serializer = FAQSerializer(
            faq
        )


        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

class CustomerFAQSearchAPIView(APIView):

    permission_classes = [
        IsAuthenticated
    ]


    def get(self, request):

        keyword = request.query_params.get(
            "search"
        )


        if not keyword:

            return Response(
                {
                    "message": "search parameter is required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        faqs = FAQ.objects.filter(
            question__icontains=keyword
        )


        if not faqs.exists():

            faqs = FAQ.objects.filter(
                answer__icontains=keyword
            )


        serializer = FAQSerializer(
            faqs,
            many=True
        )


        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )