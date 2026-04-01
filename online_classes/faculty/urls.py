from django.urls import path
from .views import faculty_dashboard

urlpatterns = [
    path('dashboard/', faculty_dashboard, name='faculty_dashboard'),
]