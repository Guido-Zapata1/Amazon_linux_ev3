from rest_framework import serializers
from .models import (
    Vehiculo, 
    Aeronave, 
    Conductor, 
    Piloto, 
    Ruta, 
    Despacho, 
    Cliente, 
    Carga
)

# ==============================================================================
# 1. Serializers de Lógica Central (Definiciones Base)
#    MOVIDO AL INICIO para evitar el NameError en DespachoSerializer
# ==============================================================================

class RutaSerializer(serializers.ModelSerializer):
    """Serializador para el modelo Ruta"""
    class Meta:
        model = Ruta
        fields = '__all__'

# ==============================================================================
# 2. Serializers de Entidades Base
# ==============================================================================

class VehiculoSerializer(serializers.ModelSerializer):
    """Serializador para el modelo Vehiculo (Terrestre)"""
    class Meta:
        model = Vehiculo
        fields = '__all__'

class AeronaveSerializer(serializers.ModelSerializer):
    """Serializador para el modelo Aeronave (Aéreo)"""
    class Meta:
        model = Aeronave
        fields = '__all__'

class ConductorSerializer(serializers.ModelSerializer):
    """Serializador para el modelo Conductor"""
    class Meta:
        model = Conductor
        fields = '__all__'

class PilotoSerializer(serializers.ModelSerializer):
    """Serializador para el modelo Piloto"""
    class Meta:
        model = Piloto
        fields = '__all__'

# ==============================================================================
# 3. Serializers de Tablas Adicionales
# ==============================================================================

class ClienteSerializer(serializers.ModelSerializer):
    """Serializador para el modelo Cliente"""
    class Meta:
        model = Cliente
        fields = '__all__'

class CargaSerializer(serializers.ModelSerializer):
    """Serializador para el modelo Carga"""
    class Meta:
        model = Carga
        fields = '__all__'

# ==============================================================================
# 4. Serializer para Despacho (Central) - Incluye Relaciones
#    Ahora usa RutaSerializer sin problema
# ==============================================================================

class DespachoSerializer(serializers.ModelSerializer):
    """
    Serializador para el modelo Despacho.
    Muestra los campos de las relaciones (Foreign Keys)
    """
    
    # OPCIÓN 2: Mostrar el Serializer completo de la entidad relacionada
    # ¡RutaSerializer ya está definido, así que esto funciona!
    ruta_info = RutaSerializer(source='ruta', read_only=True)
    
    class Meta:
        model = Despacho
        # Al usar '__all__', también se incluye el campo 'ruta' (FK) y 'ruta_info' (Serializer)
        fields = '__all__' 
        # Si deseas mostrar explícitamente la información de las claves foráneas, puedes usar:
        # fields = ('id', 'estado', 'ruta', 'ruta_info', 'vehiculo', 'conductor')