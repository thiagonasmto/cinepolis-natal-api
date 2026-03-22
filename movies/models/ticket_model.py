import uuid
from django.db import models
from django.contrib.auth.models import User


class Ticket(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    session = models.ForeignKey("Session", on_delete=models.CASCADE)
    seat = models.OneToOneField("Seat", on_delete=models.CASCADE)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ticket {self.id}"