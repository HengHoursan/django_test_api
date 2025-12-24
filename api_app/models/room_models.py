from django.db import models

class Room(models.Model):
    class Meta:
        db_table = 'room'
    room_number = models.CharField(max_length=10, unique=True)
    room_type = models.CharField(max_length=50) # e.g., 'Single', 'Double', 'Suite'
    price_per_night = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return f"Room {self.room_number} ({self.room_type})"
