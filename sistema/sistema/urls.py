from django.urls import path
from . import views, include

urlpatterns = [
    path('inicio/', views.inicio)
    # Acá incluir las rutas para la app de visitas
]
