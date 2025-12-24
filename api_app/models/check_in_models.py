from django.db import models

class CheckIn(models.Model):
    class Meta:
        db_table = 'check_in'
    guest = models.ForeignKey('Guest', on_delete=models.CASCADE)
    room = models.ForeignKey('Room', on_delete=models.CASCADE)
    check_in_date = models.DateField()
    duration_days = models.IntegerField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        guest_name = getattr(self.guest, 'full_name', 'N/A')
        room_number = getattr(self.room, 'room_number', 'N/A')
        return f"Check-in: {guest_name} in Room {room_number} on {self.check_in_date}"