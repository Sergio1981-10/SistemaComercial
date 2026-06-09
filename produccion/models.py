from django.db import models

from productos.models import Producto
from usuarios.models import Empleado
from control.models import Estado

class Receta(models.Model):
    """
    Receta asociada a un producto elaborado.
    Cada producto elaborado tendrá
    una única receta.
    """

    producto = models.OneToOneField(
        Producto,
        on_delete=models.PROTECT,
        limit_choices_to={
            'tipo_producto': 'elaborado'
        }
    )

    descripcion = models.TextField(
        blank=True,
        null=True
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.producto.nombre
    
class RecetaDetalle(models.Model):
    """
    Ingredientes o insumos
    necesarios para fabricar
    el producto.
    """

    receta = models.ForeignKey(
        Receta,
        on_delete=models.CASCADE,
        related_name='ingredientes'
    )

    producto = models.ForeignKey(
        Producto,
        on_delete=models.PROTECT,
        limit_choices_to={
            'tipo_producto': 'insumo'
        }
    )

    cantidad = models.DecimalField(
        max_digits=12,
        decimal_places=3
    )

    def __str__(self):
        return (
            f"{self.producto.nombre}"
        )

class Produccion(models.Model):
    """
    Registro principal de una producción.
    """

    fecha = models.DateTimeField()

    producto_final = models.ForeignKey(
        Producto,
        on_delete=models.PROTECT,
        limit_choices_to={
            'tipo_producto': 'elaborado'
        }
    )

    receta = models.ForeignKey(
        Receta,
        on_delete=models.PROTECT
    )

    cantidad = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    empleado = models.ForeignKey(
        Empleado,
        on_delete=models.PROTECT
    )

    estado = models.ForeignKey(
        Estado,
        on_delete=models.PROTECT,
        limit_choices_to={
            'tipo_estado': 'Produccion'
        }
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
            f"Producción #{self.id}"
        )

class ProduccionDetalle(models.Model):
    """
    Insumos consumidos
    durante una producción.
    """

    produccion = models.ForeignKey(
        Produccion,
        on_delete=models.CASCADE,
        related_name='detalles'
    )

    producto = models.ForeignKey(
        Producto,
        on_delete=models.PROTECT
    )

    cantidad = models.DecimalField(
        max_digits=12,
        decimal_places=3
    )

    def __str__(self):
        return (
            f"{self.producto.nombre}"
        )

