from rest_framework import serializers
from ..models.ticket_model import Ticket

class TicketSerializer(serializers.ModelSerializer):
    movie = serializers.CharField(source="session.movie.title")
    show_time = serializers.DateTimeField(source="session.show_time")
    seat = serializers.SerializerMethodField()

    class Meta:
        model = Ticket
        fields = [
            "id",
            "movie",
            "show_time",
            "seat",
            "created_at",
        ]

    def get_seat(self, obj):
        return f"{obj.seat.row}{obj.seat.number}"