from django import forms

from .models import Label, Status, Task


class TailwindFormMixin:
    def apply_tailwind_styles(self):
        for field in self.fields.values():
            widget = field.widget

            if isinstance(widget, forms.CheckboxInput):
                css_class = (
                    'h-4 w-4 rounded border-gray-300 '
                    'text-blue-600 focus:ring-blue-500'
                )
            elif isinstance(widget, (forms.SelectMultiple, forms.Select)):
                css_class = (
                    'mt-1 block w-full rounded-md border border-gray-300 '
                    'bg-white px-3 py-2 shadow-sm focus:border-blue-500 '
                    'focus:outline-none focus:ring-1 focus:ring-blue-500'
                )
            elif isinstance(widget, forms.Textarea):
                css_class = (
                    'mt-1 block w-full rounded-md border border-gray-300 '
                    'px-3 py-2 shadow-sm focus:border-blue-500 '
                    'focus:outline-none focus:ring-1 focus:ring-blue-500'
                )
            else:
                css_class = (
                    'mt-1 block w-full rounded-md border border-gray-300 '
                    'px-3 py-2 shadow-sm focus:border-blue-500 '
                    'focus:outline-none focus:ring-1 focus:ring-blue-500'
                )

            widget.attrs['class'] = css_class


class StatusForm(TailwindFormMixin, forms.ModelForm):
    class Meta:
        model = Status
        fields = ['name']
        labels = {'name': 'Nombre'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_tailwind_styles()


class LabelForm(TailwindFormMixin, forms.ModelForm):
    class Meta:
        model = Label
        fields = ['name']
        labels = {'name': 'Nombre'}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_tailwind_styles()


class TaskForm(TailwindFormMixin, forms.ModelForm):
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
            'labels': forms.SelectMultiple(attrs={'size': 5}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['executor'].label_from_instance = (
            lambda user: user.get_full_name() or user.username
        )
        self.apply_tailwind_styles()