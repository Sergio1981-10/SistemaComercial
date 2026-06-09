from django.contrib import admin

from .models import (
    Promocion,
    PromocionProducto
)


class PromocionProductoInline(admin.TabularInline):
    model = PromocionProducto
    extra = 1


@admin.register(Promocion)
class PromocionAdmin(admin.ModelAdmin):

    list_display = (
        'nombre',
        'porcentaje_descuento',
        'fecha_inicio',
        'fecha_fin',
        'activa'
    )

    list_filter = (
        'activa',
    )

    search_fields = (
        'nombre',
    )

    inlines = [
        PromocionProductoInline
    ]

