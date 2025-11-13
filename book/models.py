from django.db import models
from django.utils import timezone

class ParkingSlot(models.Model):
    name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Booking(models.Model):
    slot = models.ForeignKey(ParkingSlot, on_delete=models.CASCADE, related_name='bookings')
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    booked_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.slot.name} - {self.date} ({self.start_time} to {self.end_time})"

    class Meta:
        ordering = ['date', 'start_time']
