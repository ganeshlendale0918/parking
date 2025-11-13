from django.shortcuts import render
from django.conf import settings
import json

def map_view(request):
    context = {
        'google_api_key': settings.GOOGLE_API_KEY,
        'latitude': 19.0330,
        'longitude': 73.0297,
    }
    return render(request, 'location/map.html', context)



def point_view(request):
    # Example multiple coordinates
    locations = [
        {"name": "Park_01", "lat":19.154795 , "lng":77.309728},
        {"name": "Park_02", "lat":19.189229, "lng":77.299028},
        {"name": "Park_03", "lat":19.186712 , "lng":77.292306},
        {"name": "Park_04", "lat":19.198404 , "lng":77.294421},
    ]

# 19.154795, 77.309728  vagi
# 19.189229, 77.299028 bhav
# 19.186712, 77.292306 chhat
# 19.198404, 77.294421 gajj

    context = {
        "locations_json": json.dumps(locations),
        "google_api_key": settings.GOOGLE_API_KEY,
    }
    return render(request, "location/point.html", context)


def multi_routes_map_view(request):
    # Define multiple routes (each with origin, destination, and color)
    routes = [
        {
            "origin": {"lat": 19.1383, "lng": 77.3210},  # Nanded
            "destination": {"lat": 18.4088, "lng": 76.5604},  # Latur
            "color": "#FF0000"
        },
        {
            "origin": {"lat": 19.1383, "lng": 77.3210},  # Nanded
            "destination": {"lat": 19.0760, "lng": 72.8777},  # Mumbai
            "color": "#0000FF"
        },
        {
            "origin": {"lat": 19.1383, "lng": 77.3210},  # Nanded
            "destination": {"lat": 19.2724, "lng": 77.1420},  # Wasmat
            "color": "#00AA00"
        },
    ]

    context = {
        "routes_json": json.dumps(routes),
        "google_api_key": settings.GOOGLE_API_KEY,
    }
    return render(request, "location/multi_routes_map.html", context)




def target(request):
    context = {
        'google_api_key': settings.GOOGLE_API_KEY,   # from settings.py
        'destination_lat': 19.46667,  # Example: Los Angeles
        'destination_lng': 76.52683,
    }
    return render(request, 'location/route.html', context)

def route_view(request):
    """
    Render Google Maps route between user's location and destination.
    Destination coordinates can come from database or static example.
    """
    context = {
        "google_api_key": settings.GOOGLE_API_KEY,
        "destination_lat": 19.46667,  # Example destination
        "destination_lng": 76.52683,
    }
    return render(request, "location/route.html", context)


# def multi_routes_map(request):
#     context = {
#         "google_api_key": settings.GOOGLE_API_KEY,
#     }
#     return render(request, "location/multi_routes_map.html", context)