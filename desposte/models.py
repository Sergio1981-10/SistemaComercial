from django.db import models

from productos.models import Producto
from usuarios.models import Empleado

class Desposte(models.Model):
    """
    Registro principal
    del proceso de desposte.
    """

    fecha = models.DateTimeField()

    producto_origen = models.ForeignKey(
        Producto,
        on_delete=models.PROTECT
    )

    peso_total = models.DecimalField(
        max_digits=12,
        decimal_places=3
    )

    empleado = models.ForeignKey(
        Empleado,
        on_delete=models.PROTECT
    )

    observaciones = models.TextField(
        blank=True,
        null=True
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            f"Desposte #{self.id}"
        )

class DesposteDetalle(models.Model):
    """
    Cortes obtenidos
    durante un desposte.
    """

    desposte = models.ForeignKey(
        Desposte,
        on_delete=models.CASCADE,
        related_name='cortes'
    )

    producto_resultante = models.ForeignKey(
        Producto,
        on_delete=models.PROTECT,
        limit_choices_to={
            'tipo_producto': 'corte'
        }
    )

    peso = models.DecimalField(
        max_digits=12,
        decimal_places=3
    )

    def __str__(self):
        return (
            f"{self.producto_resultante.nombre}"
        )

