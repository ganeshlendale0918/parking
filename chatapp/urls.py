# from django.urls import path
# from . import views

# urlpatterns = [
#     path("", views.chatbot_page, name="chatbot_page"),
#     path("ask/", views.ask_gemini, name="ask_gemini"),
# ]


from django.urls import path
from . import views

urlpatterns = [
    path('gemini/', views.chatbot_page, name='chatbot_page'),
    path('ask/', views.ask_gemini, name='ask_gemini'),
]
