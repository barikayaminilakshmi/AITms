from django.db import models

from apps.users.models import User


class AIConversation(models.Model):

    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    question = models.TextField()

    answer = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):

        return f"{self.customer.email} - {self.question}"