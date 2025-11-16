# transporte/views.py (ACTUALIZADO CON @login_required)

from rest_framework import viewsets
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.db.utils import IntegrityError 
from django.contrib import messages 

# --- 1. IMPORTAR EL DECORADOR DE AUTENTICACIÓN ---
from django.contrib.auth.decorators import login_required 

# Importar Formularios y Modelos
from .forms import (
    AeronaveForm, VehiculoForm, ConductorForm, PilotoForm,
    ClienteForm, CargaForm, RutaForm, DespachoForm
)
from .models import (
    Vehiculo, Aeronave, Conductor, Piloto, Ruta, Despacho, Cliente, Carga, models
)
# (Asegúrate de que tu archivo 'serializer.py' (singular) exista)
from .serializer import (
    VehiculoSerializer, AeronaveSerializer, ConductorSerializer, PilotoSerializer, 
    RutaSerializer, DespachoSerializer, ClienteSerializer, CargaSerializer
)

# ==============================================================================
# 1. FUNCIONES DE VISTA HTML (HOME Y CRUDs)
#    (Ahora protegidas por Sesiones de Django)
# ==============================================================================

@login_required # <<< AÑADIDO
def home_view(request):
    try:
        lista_aeronaves = Aeronave.objects.all()
    except Exception:
        lista_aeronaves = []
    contexto = { 'aeronaves': lista_aeronaves }
    return render(request, 'transporte/home.html', contexto)

# --- CRUD Aeronave ---
@login_required # <<< AÑADIDO
def aeronave_crud_view(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'create':
            form = AeronaveForm(request.POST)
            if form.is_valid():
                try: form.save(); messages.success(request, 'Aeronave creada.')
                except IntegrityError: messages.error(request, f"Error: La matrícula '{request.POST.get('matricula')}' ya existe.")
            else: messages.error(request, 'Error al crear: El formulario no es válido.')
            return redirect('aeronaves-crud')
        elif action == 'update':
            instance = get_object_or_404(Aeronave, matricula=request.POST.get('old_matricula'))
            form = AeronaveForm(request.POST, instance=instance)
            if form.is_valid(): form.save(); messages.success(request, 'Aeronave actualizada.')
            else: messages.error(request, 'Error al actualizar: El formulario no es válido.')
            return redirect('aeronaves-crud')
        elif action == 'delete':
            instance = get_object_or_404(Aeronave, matricula=request.POST.get('matricula'))
            instance.delete(); messages.success(request, f'Aeronave eliminada.')
            return redirect('aeronaves-crud')

    # Lógica GET
    lista_aeronaves = Aeronave.objects.all()
    search_query = request.GET.get('q', '') 
    if search_query:
        lista_aeronaves = lista_aeronaves.filter(Q(matricula__icontains=search_query) | Q(modelo__icontains=search_query)).distinct()
    form_crear = AeronaveForm()
    contexto = {'aeronaves': lista_aeronaves, 'search_query': search_query, 'form_crear': form_crear}
    return render(request, 'transporte/aeronaves_crud.html', contexto)

# --- CRUD Vehículo ---
@login_required # <<< AÑADIDO
def vehiculo_crud_view(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'create':
            form = VehiculoForm(request.POST)
            if form.is_valid():
                try: form.save(); messages.success(request, 'Vehículo creado.')
                except IntegrityError: messages.error(request, f"Error: La patente '{request.POST.get('patente')}' ya existe.")
            else: messages.error(request, 'Error al crear: El formulario no es válido.')
            return redirect('vehiculos-crud')
        elif action == 'update':
            instance = get_object_or_404(Vehiculo, patente=request.POST.get('old_patente'))
            form = VehiculoForm(request.POST, instance=instance)
            if form.is_valid(): form.save(); messages.success(request, 'Vehículo actualizado.')
            else: messages.error(request, 'Error al actualizar: El formulario no es válido.')
            return redirect('vehiculos-crud')
        elif action == 'delete':
            instance = get_object_or_404(Vehiculo, patente=request.POST.get('patente'))
            instance.delete(); messages.success(request, f'Vehículo eliminado.')
            return redirect('vehiculos-crud')

    # Lógica GET
    lista_vehiculos = Vehiculo.objects.all()
    search_query = request.GET.get('q', '') 
    if search_query:
        lista_vehiculos = lista_vehiculos.filter(Q(patente__icontains=search_query) | Q(modelo__icontains=search_query)).distinct()
    form_crear = VehiculoForm()
    contexto = {'vehiculos': lista_vehiculos, 'search_query': search_query, 'form_crear': form_crear}
    return render(request, 'transporte/vehiculos_crud.html', contexto)

# --- CRUD Conductor ---
@login_required # <<< AÑADIDO
def conductor_crud_view(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'create':
            form = ConductorForm(request.POST)
            if form.is_valid():
                try: form.save(); messages.success(request, 'Conductor creado.')
                except IntegrityError: messages.error(request, f"Error: El RUT '{request.POST.get('rut')}' ya existe.")
            else: messages.error(request, 'Error al crear: El formulario no es válido.')
            return redirect('conductor-crud')
        elif action == 'update':
            instance = get_object_or_404(Conductor, id=request.POST.get('id'))
            form = ConductorForm(request.POST, instance=instance)
            if form.is_valid(): form.save(); messages.success(request, 'Conductor actualizado.')
            else: messages.error(request, 'Error al actualizar: El formulario no es válido.')
            return redirect('conductor-crud')
        elif action == 'delete':
            instance = get_object_or_404(Conductor, id=request.POST.get('id'))
            instance.delete(); messages.success(request, f'Conductor eliminado.')
            return redirect('conductor-crud')

    # Lógica GET
    lista_conductores = Conductor.objects.all()
    search_query = request.GET.get('q', '') 
    if search_query:
        lista_conductores = lista_conductores.filter(Q(rut__icontains=search_query) | Q(nombre_completo__icontains=search_query)).distinct()
    form_crear = ConductorForm()
    contexto = {'conductores': lista_conductores, 'search_query': search_query, 'form_crear': form_crear}
    return render(request, 'transporte/conductor_crud.html', contexto)

# --- CRUD Piloto ---
@login_required # <<< AÑADIDO
def piloto_crud_view(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'create':
            form = PilotoForm(request.POST)
            if form.is_valid():
                try: form.save(); messages.success(request, 'Piloto creado.')
                except IntegrityError: messages.error(request, f"Error: El RUT '{request.POST.get('rut')}' ya existe.")
            else: messages.error(request, 'Error al crear: El formulario no es válido.')
            return redirect('piloto-crud')
        elif action == 'update':
            instance = get_object_or_404(Piloto, id=request.POST.get('id'))
            form = PilotoForm(request.POST, instance=instance)
            if form.is_valid(): form.save(); messages.success(request, 'Piloto actualizado.')
            else: messages.error(request, 'Error al actualizar: El formulario no es válido.')
            return redirect('piloto-crud')
        elif action == 'delete':
            instance = get_object_or_404(Piloto, id=request.POST.get('id'))
            instance.delete(); messages.success(request, f'Piloto eliminado.')
            return redirect('piloto-crud')

    # Lógica GET
    lista_pilotos = Piloto.objects.all()
    search_query = request.GET.get('q', '') 
    if search_query:
        lista_pilotos = lista_pilotos.filter(Q(rut__icontains=search_query) | Q(nombre_completo__icontains=search_query)).distinct()
    form_crear = PilotoForm()
    contexto = {'pilotos': lista_pilotos, 'search_query': search_query, 'form_crear': form_crear}
    return render(request, 'transporte/piloto_crud.html', contexto)

# --- CRUD Cliente ---
@login_required # <<< AÑADIDO
def cliente_crud_view(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'create':
            form = ClienteForm(request.POST)
            if form.is_valid():
                try: form.save(); messages.success(request, 'Cliente creado.')
                except IntegrityError: messages.error(request, f"Error: El RUT '{request.POST.get('rut_cliente')}' ya existe.")
            else: messages.error(request, 'Error al crear: El formulario no es válido.')
            return redirect('cliente-crud')
        elif action == 'update':
            instance = get_object_or_404(Cliente, id=request.POST.get('id'))
            form = ClienteForm(request.POST, instance=instance)
            if form.is_valid(): form.save(); messages.success(request, 'Cliente actualizado.')
            else: messages.error(request, 'Error al actualizar: El formulario no es válido.')
            return redirect('cliente-crud')
        elif action == 'delete':
            instance = get_object_or_404(Cliente, id=request.POST.get('id'))
            instance.delete(); messages.success(request, f'Cliente eliminado.')
            return redirect('cliente-crud')

    # Lógica GET
    lista_clientes = Cliente.objects.all()
    search_query = request.GET.get('q', '') 
    if search_query:
        lista_clientes = lista_clientes.filter(Q(rut_cliente__icontains=search_query) | Q(nombre_empresa__icontains=search_query)).distinct()
    form_crear = ClienteForm()
    contexto = {'clientes': lista_clientes, 'search_query': search_query, 'form_crear': form_crear}
    return render(request, 'transporte/cliente_crud.html', contexto)

# --- CRUD Ruta ---
@login_required 
def ruta_crud_view(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'create':
            form = RutaForm(request.POST)
            if form.is_valid():
                try: form.save(); messages.success(request, 'Ruta creada.')
                except IntegrityError: messages.error(request, f"Error: La ruta '{request.POST.get('nombre_ruta')}' ya existe.")
            else: messages.error(request, 'Error al crear: El formulario no es válido.')
            return redirect('ruta-crud')
        elif action == 'update':
            instance = get_object_or_404(Ruta, id=request.POST.get('id'))
            form = RutaForm(request.POST, instance=instance)
            if form.is_valid(): form.save(); messages.success(request, 'Ruta actualizada.')
            else: messages.error(request, 'Error al actualizar: El formulario no es válido.')
            return redirect('ruta-crud')
        elif action == 'delete':
            instance = get_object_or_404(Ruta, id=request.POST.get('id'))
            instance.delete(); messages.success(request, f'Ruta eliminada.')
            return redirect('ruta-crud')

    # Lógica GET
    lista_rutas = Ruta.objects.all()
    search_query = request.GET.get('q', '') 
    if search_query:
        lista_rutas = lista_rutas.filter(Q(nombre_ruta__icontains=search_query) | Q(origen__icontains=search_query) | Q(destino__icontains=search_query)).distinct()
    form_crear = RutaForm()
    contexto = {'rutas': lista_rutas, 'search_query': search_query, 'form_crear': form_crear}
    return render(request, 'transporte/ruta_crud.html', contexto)

# --- CRUD Carga ---
@login_required # <<< AÑADIDO
def carga_crud_view(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'create':
            form = CargaForm(request.POST)
            if form.is_valid(): form.save(); messages.success(request, 'Carga creada.')
            else: messages.error(request, 'Error al crear: El formulario no es válido.')
            return redirect('carga-crud')
        elif action == 'update':
            instance = get_object_or_404(Carga, id=request.POST.get('id'))
            form = CargaForm(request.POST, instance=instance)
            if form.is_valid(): form.save(); messages.success(request, 'Carga actualizada.')
            else: messages.error(request, 'Error al actualizar: El formulario no es válido.')
            return redirect('carga-crud')
        elif action == 'delete':
            instance = get_object_or_404(Carga, id=request.POST.get('id'))
            instance.delete(); messages.success(request, f'Carga eliminada.')
            return redirect('carga-crud')

    # Lógica GET
    lista_cargas = Carga.objects.all()
    search_query = request.GET.get('q', '') 
    if search_query:
        lista_cargas = lista_cargas.filter(Q(descripcion__icontains=search_query) | Q(tipo_mercancia__icontains=search_query)).distinct()
    form_crear = CargaForm()
    contexto = {'cargas': lista_cargas, 'search_query': search_query, 'form_crear': form_crear}
    return render(request, 'transporte/carga_crud.html', contexto)

# --- CRUD Despacho ---
@login_required 
def despacho_crud_view(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'create':
            form = DespachoForm(request.POST)
            if form.is_valid(): form.save(); messages.success(request, 'Despacho creado.')
            else: messages.error(request, 'Error al crear: El formulario no es válido.')
            return redirect('despacho-crud')
        elif action == 'update':
            instance = get_object_or_404(Despacho, id=request.POST.get('id'))
            form = DespachoForm(request.POST, instance=instance)
            if form.is_valid(): form.save(); messages.success(request, 'Despacho actualizado.')
            else: messages.error(request, 'Error al actualizar: El formulario no es válido.')
            return redirect('despacho-crud')
        elif action == 'delete':
            instance = get_object_or_404(Despacho, id=request.POST.get('id'))
            instance.delete(); messages.success(request, f'Despacho eliminado.')
            return redirect('despacho-crud')

    # Lógica GET
    lista_despachos = Despacho.objects.all()
    search_query = request.GET.get('q', '') 
    if search_query:
        lista_despachos = lista_despachos.filter(Q(ruta__nombre_ruta__icontains=search_query) | Q(estado__icontains=search_query)).distinct()
    form_crear = DespachoForm()
    contexto = {'despachos': lista_despachos, 'search_query': search_query, 'form_crear': form_crear}
    return render(request, 'transporte/despacho_crud.html', contexto)


# ==============================================================================
# 2. ViewSets para la API (DRF)
#    (Protegidos globalmente por JWT en settings.py)
# ==============================================================================
class VehiculoViewSet(viewsets.ModelViewSet):
    queryset = Vehiculo.objects.all()
    serializer_class = VehiculoSerializer

class AeronaveViewSet(viewsets.ModelViewSet):
    queryset = Aeronave.objects.all()
    serializer_class = AeronaveSerializer

class ConductorViewSet(viewsets.ModelViewSet):
    queryset = Conductor.objects.all()
    serializer_class = ConductorSerializer

class PilotoViewSet(viewsets.ModelViewSet): 
    queryset = Piloto.objects.all()
    serializer_class = PilotoSerializer

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer

class CargaViewSet(viewsets.ModelViewSet):
    queryset = Carga.objects.all()
    serializer_class = CargaSerializer

class RutaViewSet(viewsets.ModelViewSet):
    queryset = Ruta.objects.all()
    serializer_class = RutaSerializer

class DespachoViewSet(viewsets.ModelViewSet):
    queryset = Despacho.objects.all()
    serializer_class = DespachoSerializer