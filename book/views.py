
#live wala
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Q
from datetime import date, timedelta, datetime, time
from .models import ParkingSlot, Booking
from .forms import BookingForm


def dashboard(request):
    """Show live availability (1-week view) for all slots"""
    today = date.today()
    end_date = today + timedelta(days=6)
    slots = ParkingSlot.objects.all()

    # Build a 7-day availability matrix
    week_days = [today + timedelta(days=i) for i in range(7)]
    availability = {}

    for slot in slots:
        availability[slot] = {}
        for day in week_days:
            # Get all bookings for this slot on that day
            booked = Booking.objects.filter(slot=slot, date=day).exists()
            availability[slot][day] = not booked  # True if free, False if booked

    bookings = Booking.objects.filter(date__range=[today, end_date]).order_by('date', 'start_time')

    return render(request, 'book/dashboard.html', {
        'slots': slots,
        'availability': availability,
        'bookings': bookings,
        'week_days': week_days,
        'today': today,
        'end_date': end_date,
    })


def book_slot(request):
    """Book a parking slot for a specific time on a day"""
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            slot = form.cleaned_data['slot']
            date_selected = form.cleaned_data['date']
            start_time = form.cleaned_data['start_time']
            end_time = form.cleaned_data['end_time']

            overlap = Booking.objects.filter(
                slot=slot,
                date=date_selected,
                start_time__lt=end_time,
                end_time__gt=start_time
            ).exists()

            if overlap:
                messages.error(request, '❌ This slot is already booked for that time.')
            else:
                form.save()
                messages.success(request, '✅ Slot booked successfully!')
                return redirect('book_dashboard')
    else:
        form = BookingForm()

    return render(request, 'book/book_slot.html', {'form': form})





# from django.shortcuts import render, redirect
# from django.contrib import messages
# from django.db.models import Q
# from datetime import date, timedelta
# from .models import ParkingSlot, Booking
# from .forms import BookingForm


# def dashboard(request):
#     """Show bookings for today + next 6 days (1 week)"""
#     today = date.today()
#     end_date = today + timedelta(days=6)

#     bookings = Booking.objects.filter(date__range=[today, end_date]).order_by('date', 'start_time')
#     slots = ParkingSlot.objects.all()

#     # Group bookings by date for easy display
#     grouped_bookings = {}
#     for day in range(7):
#         current_day = today + timedelta(days=day)
#         grouped_bookings[current_day] = bookings.filter(date=current_day)

#     return render(request, 'book/dashboard.html', {
#         'slots': slots,
#         'grouped_bookings': grouped_bookings,
#         'today': today,
#         'end_date': end_date
#     })


# def book_slot(request):
#     """Book a parking slot for a specific time on a day"""
#     if request.method == 'POST':
#         form = BookingForm(request.POST)
#         if form.is_valid():
#             slot = form.cleaned_data['slot']
#             date_selected = form.cleaned_data['date']
#             start_time = form.cleaned_data['start_time']
#             end_time = form.cleaned_data['end_time']

#             # Check for overlapping bookings
#             overlap = Booking.objects.filter(
#                 slot=slot,
#                 date=date_selected,
#                 start_time__lt=end_time,
#                 end_time__gt=start_time
#             ).exists()

#             if overlap:
#                 messages.error(request, '❌ This slot is already booked for that time.')
#             else:
#                 form.save()
#                 messages.success(request, '✅ Slot booked successfully!')
#                 return redirect('book_dashboard')
#     else:
#         form = BookingForm()

#     return render(request, 'book/book_slot.html', {'form': form})
