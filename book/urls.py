from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='book_dashboard'),
    path('book/', views.book_slot, name='book_slot'),
]
