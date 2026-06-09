from django.contrib import admin

from .models import (
    Carrito,
    CarritoDetalle
)


class CarritoDetalleInline(admin.TabularInline):
    model = CarritoDetalle
    extra = 1


@admin.register(Carrito)
class CarritoAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'cliente',
        'activo',
        'fecha_creacion'
    )

    list_filter = (
        'activo',
    )

    inlines = [
        CarritoDetalleInline
    ]

