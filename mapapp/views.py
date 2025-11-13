
from django.shortcuts import render

def map_view(request):
    destination = {
        "lat": 19.283354,   # Replace with your destination
        "lng":  77.372307,
        "name": "Target Location"
    }
    return render(request, "mapapp/map.html", {"destination": destination})
