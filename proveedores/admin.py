from django.contrib import admin
from .models import Proveedor


@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):

    list_display = (
        'nombre',
        'cuit',
        'telefono',
        'activo'
    )

    search_fields = (
        'nombre',
        'cuit'
    )

    list_filter = (
        'activo',
    )
    