from django.contrib import admin

from .models import (
    Compra,
    CompraDetalle
)


class CompraDetalleInline(admin.TabularInline):
    model = CompraDetalle
    extra = 1


@admin.register(Compra)
class CompraAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'fecha',
        'proveedor',
        'estado',
        'sucursal',
        'total'
    )

    search_fields = (
        'id',
        'numero_factura'
    )

    list_filter = (
        'sucursal',
        'proveedor'
    )

    inlines = [
        CompraDetalleInline
    ]


@admin.register(CompraDetalle)
class CompraDetalleAdmin(admin.ModelAdmin):

    list_display = (
        'compra',
        'producto',
        'cantidad',
        'precio_unitario',
        'subtotal'
    )

