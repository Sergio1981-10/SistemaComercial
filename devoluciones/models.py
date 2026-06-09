from django.db import models

from ventas.models import Venta
from productos.models import Producto

class Devolucion(models.Model):
    """
    Cabecera principal de una devolución.
    """

    venta = models.ForeignKey(
        Venta,
        on_delete=models.PROTECT,
        related_name='devoluciones'
    )

    fecha = models.DateTimeField()

    motivo = models.TextField()

    monto_total = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Devolución #{self.id}"

class DevolucionDetalle(models.Model):
    """
    Productos devueltos.
    """

    devolucion = models.ForeignKey(
        Devolucion,
        on_delete=models.CASCADE,
        related_name='detalles'
    )

    producto = models.ForeignKey(
        Producto,
        on_delete=models.PROTECT
    )

    cantidad = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    def __str__(self):
        return self.producto.nombre

