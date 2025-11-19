from django import forms
from .models import Reserva

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['rut', 'fecha_inicio', 'duracion']

        widgets = {
            'rut': forms.TextInput(attrs={'class': 'form-control'}),
            'fecha_inicio': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'duracion': forms.Select(attrs={'class': 'form-control'}),
        }