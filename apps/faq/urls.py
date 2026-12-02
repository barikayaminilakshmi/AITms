from django.urls import path

from .views import AdminCreateFAQAPIView
from .views import AdminFAQListAPIView
from .views import AdminFAQDetailAPIView
from .views import AdminFAQUpdateAPIView
from .views import AdminFAQDeleteAPIView 
from .views import CustomerFAQListAPIView
from .views import CustomerFAQDetailAPIView
from .views import CustomerFAQSearchAPIView

urlpatterns = [
    path(
    "",
    CustomerFAQListAPIView.as_view(),
    name="faq-list"
    ),

    path(
    "<int:faq_id>/",
    CustomerFAQDetailAPIView.as_view(),
    name="faq-detail"
    ),


    path(
    "search/",
    CustomerFAQSearchAPIView.as_view(),
    name="faq-search"
    ),

    path(
        "admin/create/",
        AdminCreateFAQAPIView.as_view(),
        name="admin-create-faq"
    ),

    path(
    "admin/",
    AdminFAQListAPIView.as_view(),
    name="admin-faq-list"
    ),

    path(
    "admin/<int:faq_id>/",
    AdminFAQDetailAPIView.as_view(),
    name="admin-faq-detail"
    ),

    path(
    "admin/<int:faq_id>/update/",
    AdminFAQUpdateAPIView.as_view(),
    name="admin-faq-update"
    ),

    path(
    "admin/<int:faq_id>/delete/",
    AdminFAQDeleteAPIView.as_view(),
    name="admin-faq-delete"
    ),
    
      

]