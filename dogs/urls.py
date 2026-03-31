from django.urls import path
from dogs.views import index
from dogs.apps import DogsConfig

app_name = DogsConfig.name #обязательно!

urlpatterns = [
    path('', index, name='index'),
]