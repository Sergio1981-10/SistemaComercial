from django.db import models


class Estado(models.Model):
    """
    Tabla reutilizable para controlar
    estados de distintos módulos.
    """

    nombre = models.CharField(
        max_length=50
    )

    tipo_estado = models.CharField(
        max_length=50
    )

    activo = models.BooleanField(
        default=True
    )

    class Meta:
        verbose_name = "Estado"
        verbose_name_plural = "Estados"

        unique_together = (
            'nombre',
            'tipo_estado'
        )

    def __str__(self):
        return (
            f"{self.tipo_estado} - "
            f"{self.nombre}"
        )
    
