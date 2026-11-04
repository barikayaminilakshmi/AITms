from django.contrib.auth.models import AbstractUser
from django.db import models
from .managers import UserManager

# Create your models here.
class User(AbstractUser):
    objects=UserManager()
    ROLE_CHOICES = [

        ("ADMIN", "Admin"),

        ("TEAM_LEAD", "Team Lead"),

        ("SUPPORT_AGENT", "Support Agent"),

        ("CUSTOMER", "Customer"),

    ]


    email = models.EmailField(
        unique=True
    )


    phone_number = models.CharField(
        max_length=15,
        blank=True,
        null=True
    )


    profile_image = models.ImageField(
        upload_to="profile_images/",
        blank=True,
        null=True
    )


    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="CUSTOMER"
    )


    google_id = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )


    is_verified = models.BooleanField(
        default=False
    )


    USERNAME_FIELD = "email"


    REQUIRED_FIELDS = [
        "username"
    ]


    def __str__(self):
        return self.email
