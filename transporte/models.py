# transporte/models.py

from django.db import models
from django.utils import timezone

# ==============================================================================
# 1. Definición de Constantes CHOICES
# ==============================================================================

TIPO_TRANSPORTE_CHOICES = (
    ('TERRESTRE', 'Terrestre'),
    ('AEREO', 'Aéreo'),
)

ESTADO_DESPACHO_CHOICES = (
    ('PENDIENTE', 'Pendiente'),
    ('EN_RUTA', 'En Ruta'),
    ('ENTREGADO', 'Entregado'),
    ('CANCELADO', 'Cancelado'),
)

# ==============================================================================
# 2. Modelos de Entidades Base
# ==============================================================================

# -- Tablas de Transporte --

class Vehiculo(models.Model):
    # Información de camiones, furgones o buses terrestres
    patente = models.CharField(max_length=15, unique=True, primary_key=True)
    modelo = models.CharField(max_length=100)
    capacidad_kg = models.IntegerField(verbose_name="Capacidad (Kg)")
    activo = models.BooleanField(default=True)
    
    def __str__(self):
        return f'Vehículo: {self.patente} ({self.modelo})'
    
    class Meta:
        verbose_name = "Vehículo Terrestre"

class Aeronave(models.Model):
    # Datos de aviones o helicópteros de transporte
    matricula = models.CharField(max_length=15, unique=True, primary_key=True)
    modelo = models.CharField(max_length=100)
    capacidad_kg = models.IntegerField(verbose_name="Capacidad (Kg)")
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f'Aeronave: {self.matricula} ({self.modelo})'
    
    class Meta:
        verbose_name = "Aeronave"

# -- Tablas de Personal --

class Conductor(models.Model):
    # Datos del personal terrestre con licencia
    rut = models.CharField(max_length=12, unique=True)
    nombre_completo = models.CharField(max_length=150)
    licencia_vigente = models.CharField(max_length=50, verbose_name="Tipo de Licencia")
    activo = models.BooleanField(default=True)
    
    def __str__(self):
        return f'Conductor: {self.nombre_completo} (RUT: {self.rut})'
    
    class Meta:
        verbose_name = "Conductor Terrestre"

class Piloto(models.Model):
    # Datos del personal aéreo con certificaciones
    rut = models.CharField(max_length=12, unique=True)
    nombre_completo = models.CharField(max_length=150)
    certificacion = models.CharField(max_length=50) 
    horas_vuelo = models.IntegerField(default=0)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f'Piloto: {self.nombre_completo} (RUT: {self.rut})'
    
    class Meta:
        verbose_name = "Piloto Aéreo"

# ==============================================================================
# 3. Modelos Adicionales (Cliente y Carga)
# ==============================================================================

class Cliente(models.Model):
    rut_cliente = models.CharField(max_length=12, unique=True)
    nombre_empresa = models.CharField(max_length=200)
    contacto = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    
    def __str__(self):
        return self.nombre_empresa

class Carga(models.Model):
    descripcion = models.CharField(max_length=255)
    peso_kg = models.FloatField(verbose_name="Peso (Kg)")
    tipo_mercancia = models.CharField(max_length=50)
    valor_declarado = models.DecimalField(max_digits=10, decimal_places=2)
    
    # Relación con Cliente
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, related_name='cargas')

    def __str__(self):
        return f'Carga N° {self.id} ({self.tipo_mercancia})'
    
    class Meta:
        verbose_name_plural = "Cargas"

# ==============================================================================
# 4. Modelo de Ruta
# ==============================================================================

class Ruta(models.Model):
    nombre_ruta = models.CharField(max_length=100, unique=True)
    origen = models.CharField(max_length=255)
    destino = models.CharField(max_length=255)
    
    # Uso de CHOICES para el tipo de transporte
    tipo_transporte = models.CharField(
        max_length=10, 
        choices=TIPO_TRANSPORTE_CHOICES, 
        default='TERRESTRE'
    )
    distancia_km = models.FloatField()

    def __str__(self):
        return f'{self.nombre_ruta} ({self.tipo_transporte})'
    
    class Meta:
        verbose_name_plural = "Rutas"

# ==============================================================================
# 5. Modelo Central: Despacho
# ==============================================================================

class Despacho(models.Model):
    fecha_hora_salida = models.DateTimeField(default=timezone.now)
    fecha_hora_llegada_estimada = models.DateTimeField(null=True, blank=True)
    
    # Uso de CHOICES para el estado del despacho
    estado = models.CharField(
        max_length=10, 
        choices=ESTADO_DESPACHO_CHOICES, 
        default='PENDIENTE'
    )
    
    # Relación M:1 con RUTAS
    ruta = models.ForeignKey(Ruta, on_delete=models.PROTECT, related_name='despachos')

    # Relación M:1 con Carga (para relacionar la carga al despacho)
    # Se utiliza SET_NULL ya que el despacho podría eliminarse, pero la carga (que tiene FK a Cliente) podría mantenerse
    carga = models.ForeignKey(
        Carga, 
        on_delete=models.SET_NULL, 
        null=True, blank=True,
        related_name='despachos_asignados'
    ) 

    # -- Campos Condicionales (Sólo uno de cada par debe tener valor) --
    
    # Transporte
    vehiculo = models.ForeignKey(
        Vehiculo, 
        on_delete=models.SET_NULL, 
        null=True, blank=True,
        related_name='despachos_terrestres',
        verbose_name="Vehículo Terrestre"
    )
    aeronave = models.ForeignKey(
        Aeronave, 
        on_delete=models.SET_NULL, 
        null=True, blank=True,
        related_name='despachos_aereos',
        verbose_name="Aeronave"
    )
    
    # Personal
    conductor = models.ForeignKey(
        Conductor, 
        on_delete=models.SET_NULL, 
        null=True, blank=True,
        related_name='despachos_asignados',
        verbose_name="Conductor"
    )
    piloto = models.ForeignKey(
        Piloto, 
        on_delete=models.SET_NULL, 
        null=True, blank=True,
        related_name='despachos_asignados',
        verbose_name="Piloto"
    )

    def __str__(self):
        return f'Despacho N° {self.id} - {self.estado} ({self.ruta.nombre_ruta})'
    
    class Meta:
        verbose_name_plural = "Despachos"
        ordering = ['-fecha_hora_salida'] # Ordenar por la fecha más reciente