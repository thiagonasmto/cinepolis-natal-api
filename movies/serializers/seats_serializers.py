from rest_framework import serializers
from ..models.seat_model import Seat
from services.seat_lock_service import SeatLockService

class SeatSerializer(serializers.ModelSerializer):
    status = serializers.SerializerMethodField()

    class Meta:
        model = Seat
        fields = ["id", "row", "number", "status"]

    def get_status(self, obj):
        if SeatLockService.is_locked(obj.session_id, obj.id):
            return "RESERVED"

        return obj.status