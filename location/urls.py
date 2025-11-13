from django.urls import path
from . import views

urlpatterns = [
    path('map/', views.map_view, name='map_view'),
    path('point/', views.point_view, name='point_view'),
    
    path('multi-routes/', views.multi_routes_map_view, name="multi_routes_map_view"),

    path("route/", views.route_view, name="route_view"),

]
