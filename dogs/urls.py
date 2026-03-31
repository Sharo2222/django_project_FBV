from django.urls import path
from dogs.views import index, breeds_list, breeds_dogs_list, breeds_list_view, breeds_dogs_list_view
from dogs.apps import DogsConfig

app_name = DogsConfig.name #обязательно!

urlpatterns = [
    path('', index, name='index'),
    path('breeds/', breeds_list_view, name='breeds'),
    path('breeds/<int:pk>/dogs/', breeds_dogs_list_view, name='breeds_dogs'),
]
