from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import ParkingSlot, VehicleEntry
from .forms import ParkingSlotForm

def dashboard(request):
    slots = ParkingSlot.objects.all().order_by('slot_number')
    return render(request, 'slot/dashboard.html', {'slots': slots})


def book_slot(request, slot_id):
    slot = get_object_or_404(ParkingSlot, id=slot_id)
    if slot.status == 'available':
        slot.status = 'occupied'
        slot.save()
        VehicleEntry.objects.create(vehicle_number="TEMP-0001", slot=slot)
    return redirect('slot_dashboard')


def release_slot(request, slot_id):
    slot = get_object_or_404(ParkingSlot, id=slot_id)
    entry = VehicleEntry.objects.filter(slot=slot, exit_time__isnull=True).first()
    if entry:
        entry.exit_time = timezone.now()
        entry.paid = True
        entry.save()
        slot.status = 'available'
        slot.save()
    return redirect('slot_dashboard')


def add_slot(request):
    if request.method == 'POST':
        form = ParkingSlotForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('slot_dashboard')
    else:
        form = ParkingSlotForm()
    return render(request, 'slot/add_slot.html', {'form': form})


def results_view(request):
    return render(request, 'slot/results.html')  # A simple template saying "Welcome to results!"

def home(request):
    return render(request,'slot/home.html')