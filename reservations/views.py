from django.shortcuts import render 
from rest_framework import viewsets
from django.urls import reverse_lazy
from . import forms as fo
from django.views.generic import ListView, UpdateView, DeleteView, CreateView, DetailView
from . import models as mod 
from . import serializer as ser
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
# Create your views here.

@login_required
def home(request):
    return render(request, "home.html")

#ROLES
class RolListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = mod.Rol
    template_name = "roles/lista_roles.html"
    context_object_name="roles"
    permission_required = "reservations.view_rol"

class RolCreateView(LoginRequiredMixin, PermissionRequiredMixin,CreateView):
    model = mod.Rol
    form_class = fo.RolForm
    template_name = "roles/form_rol.html"
    success_url = reverse_lazy("roles")
    permission_required = "reservations.add_rol"

class RolUpdateView(LoginRequiredMixin, PermissionRequiredMixin,UpdateView):
    model = mod.Rol
    form_class = fo.RolForm
    template_name = "roles/form_rol.html"
    success_url = reverse_lazy("roles")
    permission_required = "reservations.change_rol"

class RolDeleteView(LoginRequiredMixin, PermissionRequiredMixin,DeleteView):
    model = mod.Rol
    template_name = "roles/eliminar_rol.html"
    success_url = reverse_lazy("roles")
    permission_required = "reservations.delete_rol"

class RolDetailView(LoginRequiredMixin, PermissionRequiredMixin,DetailView):
    model = mod.Rol
    template_name = "roles/detalle_rol.html"
    context_object_name = "rol"
    permission_required = "reservations.view_rol"

class RolViewSet (viewsets.ModelViewSet):
    queryset = mod.Rol.objects.all()
    serializer_class = ser.RolSerializer

#USUARIOS
class UsuarioListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = mod.Usuario
    template_name = "usuarios/lista_usuario.html"
    context_object_name="usuarios"
    permission_required = "reservations.view_usuario"

class UsuarioCreateView(LoginRequiredMixin, PermissionRequiredMixin,CreateView):
    model = mod.Usuario
    form_class = fo.UsuarioForm
    template_name = "usuarios/form_usuario.html"
    success_url = reverse_lazy("usuarios")
    permission_required = "reservations.add_usuario"

class UsuarioUpdateView(LoginRequiredMixin, PermissionRequiredMixin,UpdateView):
    model = mod.Usuario
    form_class = fo.UsuarioForm
    template_name = "usuarios/form_usuario.html"
    success_url = reverse_lazy("usuarios")
    permission_required = "reservations.change_usuario"

class UsuarioDeleteView(LoginRequiredMixin, PermissionRequiredMixin,DeleteView):
    model = mod.Usuario
    template_name = "usuarios/eliminar_usuario.html"
    success_url = reverse_lazy("usuarios")
    permission_required = "reservations.delete_usuario"

class UsuarioDetailView(LoginRequiredMixin, PermissionRequiredMixin,DetailView):
    model = mod.Usuario
    template_name = "usuarios/detalle_usuario.html"
    context_object_name = "usuario"
    permission_required = "reservations.view_usuario"

class UsuarioViewSet (viewsets.ModelViewSet):
    queryset = mod.Usuario.objects.all()
    serializer_class = ser.UsuarioSerializer

#RESTAURANTE
class RestauranteListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = mod.Restaurante
    template_name = "restaurante/lista_restaurante.html"
    context_object_name="restaurante"
    permission_required = "reservations.view_restaurante"

class RestauranteCreateView(LoginRequiredMixin, PermissionRequiredMixin,CreateView):
    model = mod.Restaurante
    form_class = fo.RestauranteForm
    template_name = "restaurante/form_restaurante.html"
    success_url = reverse_lazy("restaurante")
    permission_required = "reservations.add_restaurante"

class RestauranteUpdateView(LoginRequiredMixin, PermissionRequiredMixin,UpdateView):
    model = mod.Restaurante
    form_class = fo.RestauranteForm
    template_name = "restaurante/form_restaurante.html"
    success_url = reverse_lazy("restaurante")
    permission_required = "reservations.change_restaurante"

class RestauranteDeleteView(LoginRequiredMixin, PermissionRequiredMixin,DeleteView):
    model = mod.Restaurante
    template_name = "restaurante/eliminar_restaurante.html"
    success_url = reverse_lazy("restaurante")
    permission_required = "reservations.delete_restaurante"

class RestauranteDetailView(LoginRequiredMixin, PermissionRequiredMixin,DetailView):
    model = mod.Restaurante
    template_name = "restaurante/detalle_restaurante.html"
    context_object_name = "restaurante"
    permission_required = "reservations.view_restaurante"

class RestauranteViewSet(viewsets.ModelViewSet):
    queryset = mod.Restaurante.objects.all()
    serializer_class = ser.RestauranteSerializer

#SECTOR

class SectorListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = mod.Sector
    template_name = "sectores/lista_sector.html"
    context_object_name="sector"
    permission_required = "reservations.view_sector"

class SectorCreateView(LoginRequiredMixin, PermissionRequiredMixin,CreateView):
    model = mod.Sector
    form_class = fo.SectorForm
    template_name = "sectores/form_sector.html"
    success_url = reverse_lazy("sector")
    permission_required = "reservations.add_sector"

class SectorUpdateView(LoginRequiredMixin, PermissionRequiredMixin,UpdateView):
    model = mod.Sector
    form_class = fo.SectorForm
    template_name = "sectores/form_sector.html"
    success_url = reverse_lazy("sector")
    permission_required = "reservations.change_sector"

class SectorDeleteView(LoginRequiredMixin, PermissionRequiredMixin,DeleteView):
    model = mod.Sector
    template_name = "sectores/eliminar_sector.html"
    success_url = reverse_lazy("sector")
    permission_required = "reservations.delete_sector"

class SectorDetailView(LoginRequiredMixin, PermissionRequiredMixin,DetailView):
    model = mod.Sector
    template_name = "sectores/detalle_sector.html"
    context_object_name = "sector"
    permission_required = "reservations.view_sector"

class SectorViewSet (viewsets.ModelViewSet):
    queryset = mod.Sector.objects.all()
    serializer_class = ser.SectorSerializer

#MESAS
class MesaListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = mod.Mesa
    template_name = "mesas/lista_mesa.html"
    context_object_name="mesa"
    permission_required = "reservations.view_mesa"

class MesaCreateView(LoginRequiredMixin, PermissionRequiredMixin,CreateView):
    model = mod.Mesa
    form_class = fo.MesaForm
    template_name = "mesas/form_mesa.html"
    success_url = reverse_lazy("mesa")
    permission_required = "reservations.add_mesa"

class MesaUpdateView(LoginRequiredMixin, PermissionRequiredMixin,UpdateView):
    model = mod.Mesa
    form_class = fo.MesaForm
    template_name = "mesas/form_mesa.html"
    success_url = reverse_lazy("mesa")
    permission_required = "reservations.change_mesa"

class MesaDeleteView(LoginRequiredMixin, PermissionRequiredMixin,DeleteView):
    model = mod.Mesa
    template_name = "mesas/eliminar_mesa.html"
    success_url = reverse_lazy("mesa")
    permission_required = "reservations.delete_mesa"

class MesaDetailView(LoginRequiredMixin, PermissionRequiredMixin,DetailView):
    model = mod.Mesa
    template_name = "mesas/detalle_mesa.html"
    context_object_name = "mesa"
    permission_required = "reservations.view_mesa"

class MesaViewSet (viewsets.ModelViewSet):
    queryset = mod.Mesa.objects.all()
    serializer_class = ser.MesaSerializer

#BLOQUEOS
class BloqueoListView(LoginRequiredMixin, PermissionRequiredMixin,ListView):
    model = mod.Bloqueo
    template_name = "bloqueos/lista_bloqueo.html"
    context_object_name="bloqueo"
    permission_required = "reservations.view_bloqueo"


class BloqueoCreateView(LoginRequiredMixin, PermissionRequiredMixin,CreateView):
    model = mod.Bloqueo
    form_class = fo.BloqueoForm
    template_name = "bloqueos/form_bloqueo.html"
    success_url = reverse_lazy("bloqueo")
    permission_required = "reservations.add_bloqueo"

class BloqueoUpdateView(LoginRequiredMixin, PermissionRequiredMixin,UpdateView):
    model = mod.Bloqueo
    form_class = fo.BloqueoForm
    template_name = "bloqueos/form_bloqueo.html"
    success_url = reverse_lazy("bloqueo")
    permission_required = "reservations.change_bloqueo"

class BloqueoDeleteView(LoginRequiredMixin, PermissionRequiredMixin,DeleteView):
    model = mod.Bloqueo
    template_name = "bloqueos/eliminar_bloqueo.html"
    success_url = reverse_lazy("bloqueo")
    permission_required = "reservations.delete_bloqueo"

class BloqueoDetailView(LoginRequiredMixin, PermissionRequiredMixin,DetailView):
    model = mod.Bloqueo
    template_name = "bloqueos/detalle_bloqueo.html"
    context_object_name = "bloqueo"
    permission_required = "reservations.view_bloqueo"

class BloqueoViewSet (viewsets.ModelViewSet):
    queryset = mod.Bloqueo.objects.all()
    serializer_class = ser.BloqueoSerializer

#RESERVAS
class ReservaListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = mod.Reserva
    template_name = "reservas/lista_reserva.html"
    context_object_name="reserva"
    permission_required = "reservations.view_reserva"

class ReservaCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = mod.Reserva
    form_class = fo.ReservaForm
    template_name = "reservas/form_reserva.html"
    success_url = reverse_lazy("reserva")
    permission_required = "reservations.add_reserva"
    

class ReservaUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = mod.Reserva
    form_class = fo.ReservaForm
    template_name = "reservas/form_reserva.html"
    success_url = reverse_lazy("reserva")
    permission_required = "reservations.change_reserva"

class ReservaDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = mod.Reserva
    template_name = "reservas/eliminar_reserva.html"
    success_url = reverse_lazy("reserva")
    permission_required = "reservations.delete_reserva"

class ReservaDetailView(LoginRequiredMixin, PermissionRequiredMixin,DetailView):
    model = mod.Reserva
    template_name = "reservas/detalle_reserva.html"
    context_object_name = "reserva"
    permission_required = "reservations.view_reserva"


class ReservaViewSet (viewsets.ModelViewSet):
    queryset = mod.Reserva.objects.all()
    serializer_class = ser.ReservaSerializer

#BITÁCORA DE CAMBIOS EN UNA RESERVA
class CambioReservaViewSet (viewsets.ModelViewSet):
    queryset = mod.CambioReserva.objects.all()
    serializer_class = ser.CambioReservaSerializer

#PARA SELECCIONAR VARIAS MESAS EN UNA RESERVA
class ReservaMesaViewSet (viewsets.ModelViewSet):
    queryset = mod.ReservaMesa.objects.all()
    serializer_class = ser.ReservaMesaSerializer