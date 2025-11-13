from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import ParkingSlot, VehicleEntry

@admin.register(ParkingSlot)
class ParkingSlotAdmin(admin.ModelAdmin):
    list_display = ('slot_number', 'status')

@admin.register(VehicleEntry)
class VehicleEntryAdmin(admin.ModelAdmin):
    list_display = ('vehicle_number', 'slot', 'entry_time', 'exit_time', 'paid')
