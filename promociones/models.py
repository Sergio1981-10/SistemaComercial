from django.db import models

from productos.models import Producto

class Promocion(models.Model):
    """
    Promociones y descuentos
    aplicables a productos.
    """

    nombre = models.CharField(
        max_length=100
    )

    descripcion = models.TextField(
        blank=True,
        null=True
    )

    porcentaje_descuento = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )

    fecha_inicio = models.DateField()

    fecha_fin = models.DateField()

    activa = models.BooleanField(
        default=True
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.nombre
    
class PromocionProducto(models.Model):
    """
    Relación entre promociones
    y productos.
    """

    promocion = models.ForeignKey(
        Promocion,
        on_delete=models.CASCADE,
        related_name='productos'
    )

    producto = models.ForeignKey(
        Producto,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return (
            f"{self.promocion.nombre}"
            f" - "
            f"{self.producto.nombre}"
        )

