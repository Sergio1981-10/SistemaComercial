from django.db import models

from clientes.models import Cliente
from usuarios.models import Empleado
from productos.models import Producto
from control.models import Estado

class Pedido(models.Model):
    """
    Pedido realizado por un cliente.
    """

    fecha = models.DateTimeField()

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT
    )

    empleado = models.ForeignKey(
        Empleado,
        on_delete=models.PROTECT
    )

    estado = models.ForeignKey(
        Estado,
        on_delete=models.PROTECT,
        limit_choices_to={
            'tipo_estado': 'Pedido'
        }
    )

    total = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    observaciones = models.TextField(
        blank=True,
        null=True
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"Pedido #{self.id}"
    
class PedidoDetalle(models.Model):
    """
    Productos incluidos
    en el pedido.
    """

    pedido = models.ForeignKey(
        Pedido,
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

    precio_unitario = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    def __str__(self):
        return self.producto.nombre

