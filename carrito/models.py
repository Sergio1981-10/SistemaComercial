from django.db import models

from clientes.models import Cliente
from productos.models import Producto

class Carrito(models.Model):
    """
    Carrito de compras
    asociado a un cliente.
    """

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    activo = models.BooleanField(
        default=True
    )

    def __str__(self):
        return (
            f"Carrito #{self.id}"
        )


class CarritoDetalle(models.Model):
    """
    Productos agregados
    al carrito.
    """

    carrito = models.ForeignKey(
        Carrito,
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

    fecha_agregado = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.producto.nombre

