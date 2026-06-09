from django.db import migrations


def crear_estados(apps, schema_editor):

    Estado = apps.get_model(
        'control',
        'Estado'
    )

    estados = [

        # VENTAS
        ('Pendiente', 'Venta'),
        ('Pagada', 'Venta'),
        ('Anulada', 'Venta'),

        # COMPRAS
        ('Pendiente', 'Compra'),
        ('Confirmada', 'Compra'),
        ('Anulada', 'Compra'),

        # PAGOS
        ('Pendiente', 'Pago'),
        ('Confirmado', 'Pago'),
        ('Rechazado', 'Pago'),

        # PEDIDOS
        ('Pendiente', 'Pedido'),
        ('Preparado', 'Pedido'),
        ('Entregado', 'Pedido'),
        ('Cancelado', 'Pedido'),

        # PRODUCCION
        ('Iniciada', 'Produccion'),
        ('En proceso', 'Produccion'),
        ('Finalizada', 'Produccion'),

    ]

    for nombre, tipo in estados:

        Estado.objects.get_or_create(
            nombre=nombre,
            tipo_estado=tipo
        )


def eliminar_estados(apps, schema_editor):

    Estado = apps.get_model(
        'control',
        'Estado'
    )

    Estado.objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('control', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(
            crear_estados,
            eliminar_estados
        ),
    ]