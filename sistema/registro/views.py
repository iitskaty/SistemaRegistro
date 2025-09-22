from django.shortcuts import render, get_object_or_404, redirect    
from django.shortcuts import render
from .models import Registro

def visitas_hoy(request):
    hoy = now().date()
    visitas=Registro.objects.filter(hora_ingreso__date=hoy)
    return render(request, 'registro/listado.html', {'registro': visitas})



