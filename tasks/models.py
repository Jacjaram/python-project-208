from django.contrib.auth.models import User
from django.db import models
from django.db.models import ProtectedError
from django.db.models.signals import pre_delete
from django.dispatch import receiver
from django.utils import timezone


class Status(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='Nombre')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Fecha de creación')

    def __str__(self):
        return self.name


class Label(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='Nombre')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Fecha de creación')

    def __str__(self):
        return self.name


class Task(models.Model):
    name = models.CharField(max_length=200, verbose_name='Nombre')
    description = models.TextField(blank=True, verbose_name='Descripción')
    status = models.ForeignKey(Status, on_delete=models.PROTECT, verbose_name='Estado')
    author = models.ForeignKey(
        User, on_delete=models.PROTECT, related_name='authored_tasks', verbose_name='Autor'
    )
    executor = models.ForeignKey(
        User, on_delete=models.PROTECT, related_name='executed_tasks', verbose_name='Ejecutor'
    )
    labels = models.ManyToManyField(Label, blank=True, verbose_name='Etiquetas')
    created_at = models.DateTimeField(default=timezone.now, verbose_name='Fecha de creación')

    def __str__(self):
        return self.name


@receiver(pre_delete, sender=Label)
def prevent_label_delete_if_used(sender, instance, **kwargs):
    """Bloquea el borrado de una etiqueta vinculada a tareas (nivel de modelo)."""
    if instance.task_set.exists():
        raise ProtectedError(
            'No se puede eliminar la etiqueta porque está en uso',
            []
        )