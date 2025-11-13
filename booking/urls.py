# from django.urls import path
# from . import views

# urlpatterns = [
#     path('add/', views.slot_form, name='slot_form'),
#     path('dashboard/', views.slot_dashboard, name='slot_dashboard'),
# ]


from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.slot_form, name='slot_form'),
    path('dashboard/', views.slot_dashboard, name='slot_dashboard'),
    path('get-slots/', views.get_slots, name='get_slots'),  # AJAX endpoint
]
