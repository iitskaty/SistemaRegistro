from django.db import models

class Registro(models.Model):
    nombre = models.CharField(max_length=100)
    rut = models.CharField(max_length=12, unique=True)
    descripcion = models.CharField(max_length=256,default="")
    hora_ingreso = models.DateTimeField(auto_now_add=True)
    hora_salida = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.nombre