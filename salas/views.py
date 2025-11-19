from django.shortcuts import render, get_object_or_404, redirect
from .models import Sala, Reserva
from .forms import ReservaForm

def lista_salas(request):
    salas = Sala.objects.all()
    return render(request, 'salas/salas_lista.html', {'salas': salas})


def detalle_sala(request, id):
    sala = get_object_or_404(Sala, id=id)
    reserva = Reserva.objects.filter(sala=sala).order_by('-fecha_inicio').first()
    return render(request, 'salas/detalle.html', {'sala': sala, 'reserva': reserva})


def reservar(request, id):
    sala = get_object_or_404(Sala, id=id)

    if not sala.disponible:
        return render(request, 'salas/error.html', {'mensaje': 'La sala no está disponible'})

    if request.method == "POST":
        form = ReservaForm(request.POST)
        if form.is_valid():
            reserva = form.save(commit=False)
            reserva.sala = sala
            reserva.save()

            sala.disponible = False
            sala.save()

            return redirect('lista_salas')
    else:
        form = ReservaForm()

    return render(request, 'salas/reservar.html', {'form': form, 'sala': sala})