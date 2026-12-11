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
    executor = forms.ModelChoiceField(
        queryset=User.objects.none(),  # Empieza vacío
        required=True,
        label='Ejecutor',
        empty_label='---------',
    )

    labels = forms.ModelMultipleChoiceField(
        queryset=Label.objects.none(),  # Empieza vacío
        required=False,
        widget=forms.SelectMultiple(
            attrs={'class': 'form-select', 'size': 5}
        ),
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

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Carga los datos REALES en el momento exacto en que se abre el formulario
        self.fields['executor'].queryset = User.objects.all()
        self.fields['labels'].queryset = Label.objects.all()
        self.fields['executor'].label_from_instance = (
            lambda user: user.get_full_name() or user.username
        )

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if self.instance.pk:
            if Task.objects.filter(name=name).exclude(pk=self.instance.pk).exists():
                raise forms.ValidationError('Ya existe una tarea con este nombre.')
        return name