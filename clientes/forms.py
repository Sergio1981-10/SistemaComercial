from django import forms
from .models import Cliente


class ClienteForm(forms.ModelForm):

    class Meta:
        model = Cliente
        fields = [
            'dni',
            'nombre',
            'apellido',
            'telefono',
            'email',
            'direccion',
            'tipo_cliente',
            'habilitado_cc',
        ]

        widgets = {
            'dni': forms.TextInput(attrs={'class': 'form-control rounded-3'}),
            'nombre': forms.TextInput(attrs={'class': 'form-control rounded-3'}),
            'apellido': forms.TextInput(attrs={'class': 'form-control rounded-3'}),
            'telefono': forms.TextInput(attrs={'class': 'form-control rounded-3'}),
            'email': forms.EmailInput(attrs={'class': 'form-control rounded-3'}),
            'direccion': forms.TextInput(attrs={'class': 'form-control rounded-3'}),
            'tipo_cliente': forms.Select(attrs={'class': 'form-select rounded-3'}),
            'habilitado_cc': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }