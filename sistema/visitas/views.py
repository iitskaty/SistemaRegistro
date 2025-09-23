from django.shortcuts import render, get_object_or_404, redirect    
from django.shortcuts import render
from .models import Visitas

def visitas_hoy(request):
    hoy = now().date()
    visitas = Visitas.objects.filter(hora_ingreso__date=hoy)
    return render(request, 'visitas/listado.html', {'visitas': visitas})



