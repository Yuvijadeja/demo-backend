from django.urls import path
from apps.home import views

urlpatterns = [
    path('home', views.home, name='home')
]
