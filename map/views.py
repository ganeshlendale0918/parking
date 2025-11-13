from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.conf import settings

def map_view(request):
    context = {
        'google_api_key': settings.GOOGLE_API_KEY,
        'destination_lat': 19.1383,   # Example: Nanded coordinates
        'destination_lng': 77.3210
    }
    return render(request, 'map/map.html', context)
