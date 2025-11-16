# logistica/urls.py

from django.contrib import admin
from django.urls import path, include
from transporte import views as transporte_views 
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

# --- 1. IMPORTAR VISTAS DE SPECTACULAR (SWAGGER) ---
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # --- RUTAS HTML (CRUDs) ---
    path('', transporte_views.home_view, name='home'), 
    path('aeronaves-crud/', transporte_views.aeronave_crud_view, name='aeronaves-crud'), 
    path('vehiculos-crud/', transporte_views.vehiculo_crud_view, name='vehiculos-crud'),
    path('conductores-crud/', transporte_views.conductor_crud_view, name='conductor-crud'),
    path('pilotos-crud/', transporte_views.piloto_crud_view, name='piloto-crud'),
    path('clientes-crud/', transporte_views.cliente_crud_view, name='cliente-crud'),
    path('rutas-crud/', transporte_views.ruta_crud_view, name='ruta-crud'),
    path('cargas-crud/', transporte_views.carga_crud_view, name='carga-crud'),
    path('despachos-crud/', transporte_views.despacho_crud_view, name='despacho-crud'),

    # --- RUTA DE LA API (DRF) ---
    path('api/v1/', include('transporte.urls')), 
    # --- RUTAS DE TOKEN JWT ---
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # --- 2. AÑADIR NUEVAS RUTAS DE SWAGGER ---
    # Genera el archivo schema.yml (necesario para Swagger)
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    # La interfaz de Swagger UI que estabas buscando
    path('api/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]

