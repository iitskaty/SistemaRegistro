from django import forms
from .models import Registro

class RegistroForm(forms.ModelForm):
    class Meta:
        model=Registro
        fields=['nombre','rut','descripcion','hora_ingreso','hora_salida']