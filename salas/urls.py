from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_salas, name='lista_salas'),
    path('sala/<int:id>/', views.detalle_sala, name='detalle_sala'),
    path('reservar/<int:id>/', views.reservar, name='reservar'),
]