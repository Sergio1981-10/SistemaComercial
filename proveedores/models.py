from django.db import models

class Proveedor(models.Model):
    """
    Empresas o personas que suministran
    mercadería al negocio.
    """

    nombre = models.CharField(
        max_length=150
    )

    telefono = models.CharField(
        max_length=30,
        blank=True,
        null=True
    )

    direccion = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    email = models.EmailField(
        blank=True,
        null=True
    )

    cuit = models.CharField(
        max_length=20,
        unique=True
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

