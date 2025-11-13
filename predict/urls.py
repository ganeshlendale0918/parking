from django.urls import path
from . import views

urlpatterns = [
    path('price/', views.price_predict, name='price_predict'),

    path('predict_page/', views.predict_page, name='predict_page'),
]
