from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('salads/', views.salads, name='salads'),
    path('desserts/', views.desserts, name='desserts'),
    path('beverages/', views.beverages, name='beverages'),
    path('sorted/', views.sorted, name='sorted'),
    path('maindishes/', views.maindishes, name='maindishes')
]