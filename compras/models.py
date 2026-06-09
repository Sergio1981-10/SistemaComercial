from django.db import models

from proveedores.models import Proveedor
from usuarios.models import Empleado
from sucursales.models import Sucursal
from productos.models import Producto
from control.models import Estado

class Compra(models.Model):
    """
    Cabecera principal de una compra.
    """

    fecha = models.DateTimeField(
        #auto_now_add=True
    )

    proveedor = models.ForeignKey(
        Proveedor,
        on_delete=models.PROTECT
    )

    estado = models.ForeignKey(
        Estado,
        on_delete=models.PROTECT,
        limit_choices_to={
            'tipo_estado': 'Compra'
        }
    )

    empleado = models.ForeignKey(
        Empleado,
        on_delete=models.PROTECT
    )

    sucursal = models.ForeignKey(
        Sucursal,
        on_delete=models.PROTECT
    )

    numero_factura = models.CharField(
        max_length=50,
        blank=True,
        null=True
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
        return f"Compra #{self.id}"

class CompraDetalle(models.Model):
    """
    Productos incluidos
    dentro de una compra.
    """

    compra = models.ForeignKey(
        Compra,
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
        return (
            f"{self.producto.nombre}"
        )

