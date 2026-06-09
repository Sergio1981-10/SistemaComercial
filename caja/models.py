from django.db import models

from ventas.models import (
    Venta,
    MedioPago
)

from compras.models import Compra

from clientes.models import (
    Cliente,
    CuentaCorriente
)

from usuarios.models import Empleado
from sucursales.models import Sucursal
from control.models import Estado

class Pago(models.Model):
    """
    Registra pagos realizados
    por clientes.
    """

    fecha = models.DateTimeField()

    medio_pago = models.ForeignKey(
        MedioPago,
        on_delete=models.PROTECT
    )

    estado = models.ForeignKey(
        Estado,
        on_delete=models.PROTECT,
        limit_choices_to={
            'tipo_estado': 'Pago'
    }
    )

    monto = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )

    venta = models.ForeignKey(
        Venta,
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )

    observaciones = models.TextField(
        blank=True,
        null=True
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"Pago #{self.id}"
    
class MovimientoCaja(models.Model):
    """
    Registra todos los movimientos
    monetarios del negocio.
    """

    TIPOS_MOVIMIENTO = [
        ('ingreso', 'Ingreso'),
        ('egreso', 'Egreso'),
    ]

    fecha = models.DateTimeField()

    empleado = models.ForeignKey(
        Empleado,
        on_delete=models.PROTECT
    )

    sucursal = models.ForeignKey(
        Sucursal,
        on_delete=models.PROTECT
    )

    tipo_movimiento = models.CharField(
        max_length=20,
        choices=TIPOS_MOVIMIENTO
    )

    monto = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    venta = models.ForeignKey(
        Venta,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    compra = models.ForeignKey(
        Compra,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    pago = models.ForeignKey(
        Pago,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    cuenta_corriente = models.ForeignKey(
        CuentaCorriente,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    concepto = models.CharField(
        max_length=255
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
            f"{self.tipo_movimiento} "
            f"- ${self.monto}"
        )
    
