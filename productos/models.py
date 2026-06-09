from django.db import models


class Categoria(models.Model):
    """
    Clasificación general de productos.

    Ejemplos:
    - Almacén
    - Bebidas
    - Carnicería
    """

    nombre = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):
        return self.nombre

class UnidadMedida(models.Model):
    """
    Unidad utilizada para controlar stock
    y realizar ventas.
    """

    nombre = models.CharField(
        max_length=50,
        unique=True
    )

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    """
    Producto comercializado o utilizado
    dentro del sistema.
    """

    TIPOS_PRODUCTO = [
        ('simple', 'Simple'),
        ('insumo', 'Insumo'),
        ('elaborado', 'Elaborado'),
        ('corte', 'Corte'),
    ]

    nombre = models.CharField(max_length=200)

    descripcion = models.TextField(
        blank=True,
        null=True
    )

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT
    )

    unidad_medida = models.ForeignKey(
        UnidadMedida,
        on_delete=models.PROTECT
    )

    tipo_producto = models.CharField(
        max_length=20,
        choices=TIPOS_PRODUCTO
    )

    precio_compra = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    precio_venta = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    stock_actual = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    stock_minimo = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    codigo_barra = models.CharField(
        max_length=100,
        unique=True
    )
    
    imagen = models.ImageField(
        upload_to='productos/',
        null=True,
        blank=True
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
    

class HistorialPrecio(models.Model):
    """
    Historial de modificaciones
    de precios.
    """

    producto = models.ForeignKey(
        Producto,
        on_delete=models.CASCADE
    )

    precio_compra = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    precio_venta = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    fecha_inicio = models.DateTimeField()

    fecha_fin = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.producto.nombre}"

