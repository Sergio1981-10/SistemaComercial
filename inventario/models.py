from django.db import models

from productos.models import Producto
from compras.models import CompraDetalle

class Lote(models.Model):
    """
    Control de stock por lote.
    Cada compra puede generar uno o varios lotes.
    """

    producto = models.ForeignKey(
        Producto,
        on_delete=models.PROTECT
    )

    compra_detalle = models.ForeignKey(
        CompraDetalle,
        on_delete=models.PROTECT
    )

    fecha_vencimiento = models.DateField(
        null=True,
        blank=True
    )

    cantidad_inicial = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    cantidad_actual = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    fecha_ingreso = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            f"Lote {self.id} - "
            f"{self.producto.nombre}"
        )

class MovimientoInventario(models.Model):
    """
    Auditoría completa de movimientos
    de stock.
    """

    TIPOS_MOVIMIENTO = [
        ('compra', 'Compra'),
        ('venta', 'Venta'),
        ('produccion', 'Producción'),
        ('desposte', 'Desposte'),
        ('ajuste', 'Ajuste'),
    ]

    producto = models.ForeignKey(
        Producto,
        on_delete=models.PROTECT
    )

    lote = models.ForeignKey(
        Lote,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    fecha = models.DateTimeField(
        auto_now_add=True
    )

    tipo_movimiento = models.CharField(
        max_length=20,
        choices=TIPOS_MOVIMIENTO
    )

    cantidad = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    referencia_id = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    referencia_tipo = models.CharField(
        max_length=50,
        blank=True,
        null=True
    )

    motivo = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return (
            f"{self.producto.nombre} - "
            f"{self.tipo_movimiento}"
        )

