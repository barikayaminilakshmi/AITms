from django.db import models
from apps.users.models import User


class Complaint(models.Model):

    CATEGORY_CHOICES = [
        ("TECHNICAL", "Technical"),
        ("PAYMENT", "Payment"),
        ("GENERAL", "General"),
    ]


    STATUS_CHOICES = [
        ("OPEN", "Open"),
        ("ACCEPTED", "Accepted"),
        ("IN_PROGRESS", "In Progress"),
        ("RESOLVED", "Resolved"),
    ]


    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="complaints"
    )


    assigned_agent = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_complaints"
    )


    ticket_id = models.CharField(
        max_length=20,
        unique=True,
        editable=False
    )


    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )


    description = models.TextField()


    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="OPEN"
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )

def save(self, *args, **kwargs):

    if not self.ticket_id:

        last_complaint = Complaint.objects.order_by(
            "-id"
        ).first()

        if last_complaint:
            last_number = int(
                last_complaint.ticket_id.replace("TKT", "")
            )
            new_number = last_number + 1
        else:
            new_number = 1

        self.ticket_id = f"TKT{new_number:04d}"

    super().save(*args, **kwargs)

    def __str__(self):
        return self.ticket_id