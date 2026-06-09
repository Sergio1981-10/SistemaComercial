from django.contrib import admin

from .models import Estado


@admin.register(Estado)
class EstadoAdmin(admin.ModelAdmin):

    list_display = (
        'nombre',
        'tipo_estado',
        'activo'
    )

    list_filter = (
        'tipo_estado',
        'activo'
    )

    search_fields = (
        'nombre',
        'tipo_estado'
    )

