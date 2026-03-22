from rest_framework import serializers
from ..models.session_model import Session

class SessionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Session
        fields = ["id", "movie", "show_time", "room", "available_seats"]
        read_only_fields = ["movie"]