from django.db import models

class Seat(models.Model):

    class SeatStatus(models.TextChoices):
        AVAILABLE = "AVAILABLE"
        RESERVED = "RESERVED"
        PURCHASED = "PURCHASED"

    session = models.ForeignKey(
        "Session",
        on_delete=models.CASCADE,
        related_name="seats"
    )

    row = models.CharField(max_length=2)
    number = models.IntegerField()

    status = models.CharField(
        max_length=20,
        choices=SeatStatus.choices,
        default=SeatStatus.AVAILABLE
    )

    reserved_until = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.row}{self.number} - {self.session}"