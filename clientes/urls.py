from django.urls import path
from . import views

app_name = 'clientes'

urlpatterns = [

    path(
        '',
        views.index,
        name='index'
    ),

    path(
        'clientes/',
        views.listar_clientes,
        name='listar_clientes'
    ),

    path(
        'clientes/nuevo/',
        views.crear_cliente,
        name='crear_cliente'
    ),

    path(
        'clientes/<int:cliente_id>/',
        views.detalle_cliente,
        name='detalle_cliente'
    ),

    path(
        'clientes/<int:cliente_id>/editar/',
        views.editar_cliente,
        name='editar_cliente'
    ),

    path(
        'clientes/<int:cliente_id>/eliminar/',
        views.eliminar_cliente,
        name='eliminar_cliente'
    ),

]