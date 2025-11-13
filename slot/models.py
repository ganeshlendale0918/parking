from django.db import models

# Create your models here.
from django.db import models
from django.utils import timezone

class ParkingSlot(models.Model):
    SLOT_STATUS = [
        ('available', 'Available'),
        ('occupied', 'Occupied'),
        ('reserved', 'Reserved'),
    ]
    slot_number = models.CharField(max_length=10, unique=True)
    status = models.CharField(max_length=20, choices=SLOT_STATUS, default='available')

    def __str__(self):
        return f"Slot {self.slot_number} - {self.status}"


class VehicleEntry(models.Model):
    vehicle_number = models.CharField(max_length=15)
    slot = models.ForeignKey(ParkingSlot, on_delete=models.SET_NULL, null=True, blank=True)
    entry_time = models.DateTimeField(default=timezone.now)
    exit_time = models.DateTimeField(null=True, blank=True)
    paid = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.vehicle_number} - {self.slot}"

    def duration(self):
        if self.exit_time:
            return self.exit_time - self.entry_time
        return timezone.now() - self.entry_time
