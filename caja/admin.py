from django.contrib import admin

from .models import (
    Pago,
    MovimientoCaja
)


@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'fecha',
        'cliente',
        'estado',
        'monto',
        'medio_pago'
    )

    search_fields = (
        'id',
    )


@admin.register(MovimientoCaja)
class MovimientoCajaAdmin(admin.ModelAdmin):

    list_display = (
        'fecha',
        'tipo_movimiento',
        'monto',
        'sucursal',
        'concepto'
    )

    list_filter = (
        'tipo_movimiento',
        'sucursal'
    )

    search_fields = (
        'concepto',
    )
