from django.contrib import admin

from .models import (
    MedioPago,
    Venta,
    VentaDetalle
)


@admin.register(MedioPago)
class MedioPagoAdmin(admin.ModelAdmin):

    list_display = (
        'nombre',
    )


class VentaDetalleInline(admin.TabularInline):
    model = VentaDetalle
    extra = 1


@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'fecha',
        'cliente',
        'estado',
        'empleado',
        'sucursal',
        'total'
    )

    list_filter = (
        'sucursal',
        'tipo_venta'
    )

    search_fields = (
        'id',
    )

    inlines = [
        VentaDetalleInline
    ]


@admin.register(VentaDetalle)
class VentaDetalleAdmin(admin.ModelAdmin):

    list_display = (
        'venta',
        'producto',
        'cantidad',
        'precio_unitario',
        'subtotal'
    )

