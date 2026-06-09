from django.contrib import admin

from .models import (
    Receta,
    RecetaDetalle,
    Produccion,
    ProduccionDetalle
)

class RecetaDetalleInline(admin.TabularInline):
    model = RecetaDetalle
    extra = 1


@admin.register(Receta)
class RecetaAdmin(admin.ModelAdmin):

    list_display = (
        'producto',
    )

    inlines = [
        RecetaDetalleInline
    ]
    
class ProduccionDetalleInline(admin.TabularInline):
    model = ProduccionDetalle
    extra = 0

@admin.register(Produccion)
class ProduccionAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'fecha',
        'producto_final',
        'cantidad',
        'estado'
    )

    list_filter = (
        'estado',
    )

    inlines = [
        ProduccionDetalleInline
    ]
