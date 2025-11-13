
from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='slot_dashboard'),
    path('book/<int:slot_id>/', views.book_slot, name='book_slot'),
    path('release/<int:slot_id>/', views.release_slot, name='release_slot'),
    path('add/', views.add_slot, name='add_slot'),

    path('',views.home,name='home'),
    path('results/', views.results_view, name='results'),
]
