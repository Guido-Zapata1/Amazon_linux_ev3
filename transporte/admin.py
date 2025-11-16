# transporte/admin.py

from django.contrib import admin

# Importa todos los modelos de tu aplicación transporte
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

# ----------------------------------------------------
# Registro Básico de Modelos
# Esto hace que cada tabla aparezca en el Panel de Admin
# ----------------------------------------------------

admin.site.register(Vehiculo)
admin.site.register(Aeronave)
admin.site.register(Conductor)
admin.site.register(Piloto)
admin.site.register(Ruta)
admin.site.register(Despacho)
admin.site.register(Cliente)
admin.site.register(Carga)

# Nota: Para una mejor experiencia, puedes usar @admin.register(Modelo) 
# y la clase ModelAdmin para personalizar cómo se ven las listas y formularios.