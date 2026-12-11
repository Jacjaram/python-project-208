from django import forms
from django.contrib.auth.models import User
from .models import Task, Status, Label

class StatusForm(forms.ModelForm):
    class Meta:
        model = Status
        fields = ['name']
        labels = {'name': 'Nombre'}

class LabelForm(forms.ModelForm):
    class Meta:
        model = Label
        fields = ['name']
        labels = {'name': 'Nombre'}

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['name', 'description', 'status', 'executor', 'labels']
        labels = {
            'name': 'Nombre',
            'description': 'Descripción',
            'status': 'Estado',
            'executor': 'Ejecutor',
            'labels': 'Etiquetas',
        }
        widgets = {
            'labels': forms.SelectMultiple(attrs={'class': 'form-select', 'size': 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['executor'].label_from_instance = (
            lambda user: user.get_full_name() or user.username
        )

    def clean_name(self):
        name = self.cleaned_data.get('name')
        tarea_existente = Task.objects.filter(name=name)
        
        if self.instance and self.instance.pk:
            tarea_existente = tarea_existente.exclude(pk=self.instance.pk)
            
        if tarea_existente.exists():
            raise forms.ValidationError('Ya existe una tarea con este nombre.')
        return name