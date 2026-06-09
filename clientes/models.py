from django.db import models

class Cliente(models.Model):
    """
    Clientes registrados dentro del sistema.
    """

    TIPOS_CLIENTE = [
        ('minorista', 'Minorista'),
        ('mayorista', 'Mayorista'),
    ]

    nombre = models.CharField(
        max_length=100
    )

    apellido = models.CharField(
        max_length=100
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

    dni = models.CharField(
        max_length=20,
        unique=True
    )

    tipo_cliente = models.CharField(
        max_length=20,
        choices=TIPOS_CLIENTE,
        default='minorista'
    )

    habilitado_cc = models.BooleanField(
        default=False
    )

    fecha_creacion = models.DateTimeField(
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class CuentaCorriente(models.Model):
    """
    Saldo actual del cliente.
    """

    cliente = models.OneToOneField(
        Cliente,
        on_delete=models.CASCADE
    )

    saldo = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    fecha_actualizacion = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"CC - {self.cliente}"

class CuentaCorrienteMovimiento(models.Model):
    """
    Historial de movimientos
    de cuenta corriente.
    """

    TIPOS_MOVIMIENTO = [
        ('deuda', 'Deuda'),
        ('pago', 'Pago'),
    ]

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE
    )

    fecha = models.DateTimeField(
        auto_now_add=True
    )

    tipo = models.CharField(
        max_length=20,
        choices=TIPOS_MOVIMIENTO
    )

    monto = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    referencia = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    def __str__(self):
        return (
            f"{self.cliente} - "
            f"{self.tipo} - "
            f"${self.monto}"
        )

