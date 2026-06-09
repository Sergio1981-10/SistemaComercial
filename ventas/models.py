from django.db import models

from clientes.models import Cliente
from usuarios.models import Empleado
from sucursales.models import Sucursal
from productos.models import Producto
from inventario.models import Lote
from control.models import Estado

class MedioPago(models.Model):
    """
    Medios de pago disponibles.
    """

    nombre = models.CharField(
        max_length=50,
        unique=True
    )

    def __str__(self):
        return self.nombre

class Venta(models.Model):
    """
    Cabecera principal de una venta.
    """

    TIPOS_VENTA = [
        ('contado', 'Contado'),
        ('credito', 'Crédito'),
    ]

    fecha = models.DateTimeField(
        #auto_now_add=True
    )

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )

    empleado = models.ForeignKey(
        Empleado,
        on_delete=models.PROTECT
    )

    sucursal = models.ForeignKey(
        Sucursal,
        on_delete=models.PROTECT
    )

    medio_pago = models.ForeignKey(
        MedioPago,
        on_delete=models.PROTECT
    )

    estado = models.ForeignKey(
        Estado,
        on_delete=models.PROTECT,
        limit_choices_to={
            'tipo_estado': 'Venta'
        }
    )

    tipo_venta = models.CharField(
        max_length=20,
        choices=TIPOS_VENTA,
        default='contado'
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
        return f"Venta #{self.id}"

class VentaDetalle(models.Model):
    """
    Productos vendidos.
    """

    venta = models.ForeignKey(
        Venta,
        on_delete=models.CASCADE,
        related_name='detalles'
    )

    producto = models.ForeignKey(
        Producto,
        on_delete=models.PROTECT
    )

    lote = models.ForeignKey(
        Lote,
        on_delete=models.PROTECT,
        null=True,
        blank=True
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

