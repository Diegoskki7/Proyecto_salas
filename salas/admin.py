from django.contrib import admin
from .models import Sala, Reserva

@admin.register(Sala)
class SalaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'capacidad', 'disponible')

@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('rut', 'sala', 'fecha_inicio', 'fecha_termino')