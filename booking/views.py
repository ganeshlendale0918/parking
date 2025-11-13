# # from django.shortcuts import render, redirect
# # from django.utils import timezone
# # from datetime import timedelta
# # from .models import Slot
# # from .forms import SlotForm

# # def slot_form(request):
# #     if request.method == 'POST':
# #         form = SlotForm(request.POST)
# #         if form.is_valid():
# #             form.save()
# #             return redirect('slot_dashboard')
# #     else:
# #         form = SlotForm()
# #     return render(request, 'booking/slot_form.html', {'form': form})


# # def slot_dashboard(request):
# #     today = timezone.now().date()
# #     next_week = today + timedelta(days=6)
# #     slots = Slot.objects.filter(date__range=[today, next_week]).order_by('date', 'start_time')
# #     return render(request, 'booking/slot_dashboard.html', {'slots': slots, 'today': today, 'next_week': next_week})


# from django.shortcuts import render, redirect
# from django.http import JsonResponse
# from django.utils import timezone
# from datetime import timedelta
# from .models import Slot
# from .forms import SlotForm

# def slot_form(request):
#     if request.method == 'POST':
#         form = SlotForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('slot_dashboard')
#     else:
#         form = SlotForm()
#     return render(request, 'booking/slot_form.html', {'form': form})


# def slot_dashboard(request):
#     today = timezone.now().date()
#     days = [(today + timedelta(days=i)) for i in range(7)]
#     return render(request, 'booking/slot_dashboard.html', {'days': days, 'today': today})


# def get_slots(request):
#     """AJAX endpoint — returns JSON data for slots"""
#     date = request.GET.get('date')
#     today = timezone.now().date()
#     next_week = today + timedelta(days=6)

#     if date:
#         slots = Slot.objects.filter(date=date).order_by('start_time')
#     else:
#         slots = Slot.objects.filter(date__range=[today, next_week]).order_by('date', 'start_time')

#     data = [
#         {
#             'date': slot.date.strftime('%Y-%m-%d'),
#             'start_time': slot.start_time.strftime('%H:%M'),
#             'end_time': slot.end_time.strftime('%H:%M'),
#             'duration': str(slot.duration)
#         }
#         for slot in slots
#     ]
#     return JsonResponse({'slots': data})





from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.utils import timezone
from datetime import timedelta
from .models import Slot
from .forms import SlotForm
from collections import defaultdict

def slot_form(request):
    if request.method == 'POST':
        form = SlotForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('slot_dashboard')
    else:
        form = SlotForm()
    return render(request, 'booking/slot_form.html', {'form': form})


def slot_dashboard(request):
    today = timezone.now().date()
    days = [(today + timedelta(days=i)) for i in range(7)]
    return render(request, 'booking/slot_dashboard.html', {'days': days, 'today': today})


def get_slots(request):
    """AJAX endpoint — returns JSON grouped by date"""
    date = request.GET.get('date')
    today = timezone.now().date()
    next_week = today + timedelta(days=6)

    if date:
        slots = Slot.objects.filter(date=date).order_by('start_time')
    else:
        slots = Slot.objects.filter(date__range=[today, next_week]).order_by('date', 'start_time')

    grouped_slots = defaultdict(list)
    for slot in slots:
        grouped_slots[slot.date.strftime('%Y-%m-%d')].append({
            'start_time': slot.start_time.strftime('%H:%M'),
            'end_time': slot.end_time.strftime('%H:%M'),
            'duration': str(slot.duration),
        })

    return JsonResponse({'grouped_slots': grouped_slots})
