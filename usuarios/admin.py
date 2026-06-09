from django.contrib import admin

from .models import (
    Rol,
    Empleado
)


@admin.register(Rol)
class RolAdmin(admin.ModelAdmin):

    list_display = (
        'nombre',
    )


@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):

    list_display = (
        'nombre',
        'apellido',
        'cargo',
        'sucursal',
        'rol',
        'activo'
    )

    search_fields = (
        'nombre',
        'apellido',
        'dni'
    )

    list_filter = (
        'rol',
        'sucursal',
        'activo'
    )