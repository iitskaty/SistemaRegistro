from django.http import HttpResponse
from .models import Registro
from .forms import RegistroForm

def inicio(request):
    return HttpResponse("¡Bienvenido a la página de inicio!")