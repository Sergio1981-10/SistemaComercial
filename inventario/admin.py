from django.contrib import admin

from .models import (
    Lote,
    MovimientoInventario
)


@admin.register(Lote)
class LoteAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'producto',
        'cantidad_inicial',
        'cantidad_actual',
        'fecha_vencimiento'
    )

    search_fields = (
        'producto__nombre',
    )


@admin.register(MovimientoInventario)
class MovimientoInventarioAdmin(admin.ModelAdmin):

    list_display = (
        'fecha',
        'producto',
        'tipo_movimiento',
        'cantidad'
    )

    list_filter = (
        'tipo_movimiento',
    )

    search_fields = (
        'producto__nombre',
    )

