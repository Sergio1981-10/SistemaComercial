from django.contrib import admin

from .models import (
    Devolucion,
    DevolucionDetalle
)


class DevolucionDetalleInline(admin.TabularInline):
    model = DevolucionDetalle
    extra = 1


@admin.register(Devolucion)
class DevolucionAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'venta',
        'fecha',
        'monto_total'
    )

    search_fields = (
        'id',
    )

    inlines = [
        DevolucionDetalleInline
    ]

