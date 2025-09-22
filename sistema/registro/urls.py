from django.urls import path
from django.contrib import admin
from . import views

urlpatterns = [
    path("visitas_hoy/", views.visitas_hoy, name="visitas_hoy"),
    path("admin/", admin.site.urls),
    path("", include("sistema.urls")),
]





