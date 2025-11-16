# transporte/forms.py

from django import forms
from .models import (
    Aeronave, Vehiculo, Conductor, Piloto, 
    Cliente, Carga, Ruta, Despacho
)

# --- Formularios de Entidades Base ---

class AeronaveForm(forms.ModelForm):
    activo = forms.BooleanField(required=False, initial=True)
    class Meta:
        model = Aeronave
        fields = ['matricula', 'modelo', 'capacidad_kg', 'activo']

class VehiculoForm(forms.ModelForm):
    activo = forms.BooleanField(required=False, initial=True)
    class Meta:
        model = Vehiculo
        fields = ['patente', 'modelo', 'capacidad_kg', 'activo']

class ConductorForm(forms.ModelForm):
    activo = forms.BooleanField(required=False, initial=True)
    class Meta:
        model = Conductor
        fields = ['rut', 'nombre_completo', 'licencia_vigente', 'activo']

class PilotoForm(forms.ModelForm):
    activo = forms.BooleanField(required=False, initial=True)
    class Meta:
        model = Piloto
        fields = ['rut', 'nombre_completo', 'certificacion', 'horas_vuelo', 'activo']

# --- Formularios de Lógica de Negocio ---

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['rut_cliente', 'nombre_empresa', 'contacto', 'telefono']

class RutaForm(forms.ModelForm):
    class Meta:
        model = Ruta
        fields = ['nombre_ruta', 'origen', 'destino', 'tipo_transporte', 'distancia_km']

class CargaForm(forms.ModelForm):
    class Meta:
        model = Carga
        fields = ['descripcion', 'peso_kg', 'tipo_mercancia', 'valor_declarado', 'cliente']

class DespachoForm(forms.ModelForm):
    class Meta:
        model = Despacho
        fields = [
            'fecha_hora_salida', 'fecha_hora_llegada_estimada', 'estado', 
            'ruta', 'carga', 'vehiculo', 'aeronave', 'conductor', 'piloto'
        ]
        # Opcional: Usar widgets de Bootstrap para fechas
        widgets = {
            'fecha_hora_salida': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'fecha_hora_llegada_estimada': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }