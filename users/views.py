from django.shortcuts import render
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.models import User
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from .forms import UserRegisterForm, UserUpdateForm
import logging

logger = logging.getLogger(__name__)

class UserListView(ListView):
    """Lista de usuarios. Pública (sin login)."""
    model = User
    template_name = 'users/user_list.html'
    context_object_name = 'users'


class UserCreateView(SuccessMessageMixin, CreateView):
    form_class = UserRegisterForm
    template_name = 'users/user_create.html'
    success_url = reverse_lazy('login')
    success_message = 'Usuario registrado con éxito'

    def form_invalid(self, form):
        logger.error(
            'REGISTRATION POST KEYS: %s',
            list(self.request.POST.keys())
        )
        logger.error(
            'REGISTRATION ERRORS: %s',
            form.errors.as_json()
        )
        return super().form_invalid(form)


class UserUpdateView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    SuccessMessageMixin,
    UpdateView
):
    """Editar usuario. Solo el propio usuario."""
    model = User
    form_class = UserUpdateForm
    template_name = 'users/user_update.html'
    success_url = reverse_lazy('users_list')
    success_message = 'Usuario actualizado con éxito'

    def test_func(self):
        return self.request.user.pk == self.kwargs['pk']


class UserDeleteView(
    LoginRequiredMixin,
    UserPassesTestMixin,
    SuccessMessageMixin,
    DeleteView
):
    """Eliminar usuario. Solo el propio usuario."""
    model = User
    template_name = 'users/user_delete.html'
    success_url = reverse_lazy('users_list')
    success_message = 'Usuario eliminado con éxito'

    def test_func(self):
        return self.request.user.pk == self.kwargs['pk']


class CustomLoginView(SuccessMessageMixin, LoginView):
    template_name = 'users/login.html'
    success_message = 'Has iniciado sesión'


class CustomLogoutView(LogoutView):
    next_page = reverse_lazy('home')

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            messages.success(request, 'Has cerrado sesión')
        return super().dispatch(request, *args, **kwargs)