from django.db import models
from datetime import timedelta
from django.core.validators import RegexValidator
#validacion rut
rut_validator = RegexValidator(
    regex=r'^\d{7,8}-[\dkK]$',
    message="El RUT debe tener formato 12345678-9 o 12345678-K"
)

class Sala(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad = models.IntegerField()
    disponible = models.BooleanField(default=True)
    #el tipo de dato booleano solo puede tener 2 opciones true o false
    def __str__(self):
        return self.nombre


class Reserva(models.Model):
    rut = models.CharField(max_length=12,validators=[rut_validator])
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)

    fecha_inicio = models.DateTimeField()
    duracion = models.IntegerField(choices=[(1, "1 hora"), (2, "2 horas")])
    fecha_termino = models.DateTimeField()
    #timedelta es una herramienta de python que sirve para sumar o restar a una fecha

    def save(self):
        self.fecha_termino = self.fecha_inicio + timedelta(hours=self.duracion)
        super().save()