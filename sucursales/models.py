from django.db import models


class Sucursal(models.Model):
    """
    Representa un local o punto de venta
    de la empresa.
    """

    nombre = models.CharField(
        max_length=100,
        unique=True
    )

    direccion = models.CharField(
        max_length=255
    )

    telefono = models.CharField(
        max_length=30,
        blank=True,
        null=True
    )

    activo = models.BooleanField(
        default=True
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.nombre

