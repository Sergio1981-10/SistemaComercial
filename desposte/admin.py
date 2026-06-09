from django.contrib import admin

from .models import (
    Desposte,
    DesposteDetalle
)


class DesposteDetalleInline(admin.TabularInline):
    model = DesposteDetalle
    extra = 1


@admin.register(Desposte)
class DesposteAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'fecha',
        'producto_origen',
        'peso_total'
    )

    inlines = [
        DesposteDetalleInline
    ]

