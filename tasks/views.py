from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db import transaction
from django.db.models import ProtectedError
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)
from django_filters.views import FilterView

from .filters import TaskFilter
from .forms import LabelForm, StatusForm, TaskForm
from .models import Label, Status, Task

# ============ ESTADOS ============

class StatusListView(LoginRequiredMixin, ListView):
    model = Status
    template_name = 'tasks/status_list.html'
    context_object_name = 'statuses'


class StatusCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Status
    form_class = StatusForm
    template_name = 'tasks/status_create.html'
    success_url = reverse_lazy('status_list')
    success_message = 'Estado creado con éxito'


class StatusUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Status
    form_class = StatusForm
    template_name = 'tasks/status_update.html'
    success_url = reverse_lazy('status_list')
    success_message = 'Estado actualizado con éxito'


    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        try:
            with transaction.atomic():
                response = super().post(request, *args, **kwargs)
            messages.success(request, 'Estado eliminado con éxito')
            return response
        except ProtectedError:
            messages.error(
                request,
                'No se puede eliminar el estado porque está en uso'
            )
            return redirect('status_list')

class StatusDeleteView(LoginRequiredMixin, DeleteView):
    model = Status
    template_name = 'tasks/status_delete.html'
    success_url = reverse_lazy('status_list')

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        try:
            with transaction.atomic():
                response = super().post(request, *args, **kwargs)
            messages.success(request, 'Estado eliminado con éxito')
            return response
        except ProtectedError:
            messages.error(
                request,
                'No se puede eliminar el estado porque está en uso'
            )
            return redirect('status_list')


# ============ TAREAS ============

class TaskListView(LoginRequiredMixin, FilterView):
    model = Task
    filterset_class = TaskFilter
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'

    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.select_related(
            'status', 'author', 'executor'
        ).prefetch_related('labels')

    def get_filterset_kwargs(self, filterset_class):
        kwargs = super().get_filterset_kwargs(filterset_class)
        kwargs['request'] = self.request
        return kwargs


class TaskDetailView(LoginRequiredMixin, DetailView):
    model = Task
    template_name = 'tasks/task_detail.html'
    context_object_name = 'task'


class TaskCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_create.html'
    success_url = reverse_lazy('task_list')
    success_message = 'Tarea creada con éxito'

    def get_initial(self):
        initial = super().get_initial()
        initial['executor'] = self.request.user.pk
        return initial

    def form_valid(self, form):
        form.instance.author = self.request.user

        if Task.objects.filter(
            name=form.instance.name,
            author=self.request.user
        ).exists():
            form.add_error('name', 'Ya existe una tarea con este nombre.')
            return self.form_invalid(form)

        return super().form_valid(form)


class TaskUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_update.html'
    success_url = reverse_lazy('task_list')
    success_message = 'Tarea actualizada con éxito'

    def form_valid(self, form):
        if Task.objects.filter(
            name=form.instance.name,
            author=form.instance.author
        ).exclude(pk=self.object.pk).exists():
            form.add_error('name', 'Ya existe una tarea con este nombre.')
            return self.form_invalid(form)

        return super().form_valid(form)


class TaskDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Task
    template_name = 'tasks/task_delete.html'
    success_url = reverse_lazy('task_list')

    def test_func(self):
        return self.get_object().author_id == self.request.user.pk

    def handle_no_permission(self):
        if self.request.user.is_authenticated:
            messages.error(
                self.request,
                'Solo el autor puede eliminar la tarea'
            )
            return redirect('task_list')

        return super().handle_no_permission()

    def form_valid(self, form):
        messages.success(
            self.request,
            'Tarea eliminada con éxito'
        )
        return super().form_valid(form)


# ============ ETIQUETAS ============

class LabelListView(LoginRequiredMixin, ListView):
    model = Label
    template_name = 'tasks/label_list.html'
    context_object_name = 'labels'


class LabelCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Label
    form_class = LabelForm
    template_name = 'tasks/label_create.html'
    success_url = reverse_lazy('label_list')
    success_message = 'Etiqueta creada con éxito'


class LabelUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Label
    form_class = LabelForm
    template_name = 'tasks/label_update.html'
    success_url = reverse_lazy('label_list')
    success_message = 'Etiqueta actualizada con éxito'


class LabelDeleteView(LoginRequiredMixin, DeleteView):
    model = Label
    template_name = 'tasks/label_delete.html'
    success_url = reverse_lazy('label_list')

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        try:
            with transaction.atomic():
                response = super().post(request, *args, **kwargs)
            messages.success(request, 'Etiqueta eliminada con éxito')
            return response
        except ProtectedError:
            messages.error(
                request,
                'No se puede eliminar la etiqueta porque está en uso'
            )
            return redirect('label_list')