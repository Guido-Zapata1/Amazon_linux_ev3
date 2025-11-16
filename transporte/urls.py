from django.urls import path, include
from rest_framework import routers
from . import views

# --- Configuración del Router de la API ---
router = routers.DefaultRouter()

# Asegúrate de que TODAS estas vistas existan en views.py
router.register(r'vehiculos', views.VehiculoViewSet)
router.register(r'aeronaves', views.AeronaveViewSet)
router.register(r'conductores', views.ConductorViewSet)
router.register(r'pilotos', views.PilotoViewSet) # <-- El error ocurre aquí
router.register(r'rutas', views.RutaViewSet)
router.register(r'despachos', views.DespachoViewSet)
router.register(r'clientes', views.ClienteViewSet)
router.register(r'cargas', views.CargaViewSet)

# --- Lista de URLs de la AplicACIÓN (Solo API) ---
urlpatterns = [
    path('', include(router.urls)),
]