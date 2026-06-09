from django.db import models
from django.contrib.auth.models import User
from sucursales.models import Sucursal

class Rol(models.Model):
    """
    Define permisos y niveles
    de acceso dentro del sistema.
    """

    nombre = models.CharField(
        max_length=50,
        unique=True
    )

    def __str__(self):
        return self.nombre

class Empleado(models.Model):
    """
    Personal que trabaja dentro
    de la empresa.
    """

    usuario = models.OneToOneField(
    User,
    on_delete=models.CASCADE,
    null=True,
    blank=True
    )

    rol = models.ForeignKey(
        Rol,
        on_delete=models.PROTECT
    )

    sucursal = models.ForeignKey(
        Sucursal,
        on_delete=models.PROTECT
    )

    nombre = models.CharField(
        max_length=100
    )

    apellido = models.CharField(
        max_length=100
    )

    cargo = models.CharField(
        max_length=100
    )

    telefono = models.CharField(
        max_length=30,
        blank=True,
        null=True
    )

    dni = models.CharField(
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
        return f"{self.nombre} {self.apellido}"

