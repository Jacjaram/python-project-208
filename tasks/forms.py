from django import forms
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
    labels = forms.ModelMultipleChoiceField(
        queryset=Label.objects.all(),
        required=False,
        widget=forms.SelectMultiple(attrs={'class': 'form-select', 'size': 5}),
        label='Etiquetas',
    )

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