from django.urls import path
from myapp.views import hello

urlpatterns = [
    path('', hello, name='home'),
    path('hello/', hello, name='hello'),
]