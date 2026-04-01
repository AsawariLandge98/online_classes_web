from django.urls import path
from .views import login_redirect 

urlpatterns = [
     path('redirect/', login_redirect),
]