from rest_framework import serializers
from api_app.models import CheckIn, Guest, Room
from .guest_serializer import GuestSerializer
from .room_serializer import RoomSerializer

class CheckInSerializer(serializers.ModelSerializer):
    guest = GuestSerializer(read_only=True)
    room = RoomSerializer(read_only=True)
    guest_id = serializers.PrimaryKeyRelatedField(
        queryset=Guest.objects.all(), source='guest', write_only=True
    )
    room_id = serializers.PrimaryKeyRelatedField(
        queryset=Room.objects.all(), source='room', write_only=True
    )

    class Meta:
        model = CheckIn
        fields = [
            'id', 'guest', 'room', 'check_in_date', 'duration_days', 
            'total_price', 'guest_id', 'room_id'
        ]
