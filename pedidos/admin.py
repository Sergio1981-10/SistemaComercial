from django.contrib import admin

from .models import (
    Pedido,
    PedidoDetalle
)


class PedidoDetalleInline(admin.TabularInline):
    model = PedidoDetalle
    extra = 1


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'fecha',
        'cliente',
        'estado',
        'total'
    )

    list_filter = (
        'estado',
    )

    search_fields = (
        'id',
    )

    inlines = [
        PedidoDetalleInline
    ]
