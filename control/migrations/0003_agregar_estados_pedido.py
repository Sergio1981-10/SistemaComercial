from django.db import migrations


def crear_estados_pedido(apps, schema_editor):

    Estado = apps.get_model(
        'control',
        'Estado'
    )

    estados = [
        ('Pendiente', 'Pedido'),
        ('Preparado', 'Pedido'),
        ('Entregado', 'Pedido'),
        ('Cancelado', 'Pedido'),
    ]

    for nombre, tipo in estados:

        Estado.objects.get_or_create(
            nombre=nombre,
            tipo_estado=tipo
        )


def eliminar_estados_pedido(apps, schema_editor):

    Estado = apps.get_model(
        'control',
        'Estado'
    )

    Estado.objects.filter(
        tipo_estado='Pedido'
    ).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('control', '0002_cargar_estados_iniciales'),
    ]

    operations = [
        migrations.RunPython(
            crear_estados_pedido,
            eliminar_estados_pedido
        ),
    ]

