"""
URL configuration for parking project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', TemplateView.as_view(template_name='home.html'), name='main-home'),

    path('users/',include('users.urls')),
    path('slot/',include('slot.urls')),
    path('book/',include('book.urls')), 
    path('location/', include('location.urls')),


    path('booking/',include('booking.urls')), 
    path('predict/', include('predict.urls')),                   #slot app urls has been connected
    path('chatapp/', include('chatapp.urls')), 
    path('mapapp/', include('mapapp.urls')),  
    path('map/', include('map.urls')),                   #slot app urls has been connected
                                  #slot app urls has been connected
                                    #slot app urls has been connected
    # path('accounts/', include('accounts.urls')),                   #slot app urls has been connected
                            #slot app urls has been connected

]
