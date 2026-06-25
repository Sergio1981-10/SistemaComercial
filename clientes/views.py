from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Q
from .models import Cliente
from .forms import ClienteForm


def index(request):
    return render(request, 'clientes/index.html')


def listar_clientes(request):
    busqueda = request.GET.get('buscar', '')

    clientes = Cliente.objects.all()

    if busqueda:
        clientes = clientes.filter(
            Q(dni__icontains=busqueda) |
            Q(nombre__icontains=busqueda) |
            Q(apellido__icontains=busqueda)
        )

    contexto = {
        'clientes': clientes,
        'busqueda': busqueda
    }

    return render(
        request,
        'clientes/lista_clientes.html',
        contexto
    )

def crear_cliente(request):

    if request.method == 'POST':

        formulario = ClienteForm(request.POST)

        if formulario.is_valid():

            formulario.save()
            messages.success(request, 'Cliente creado exitosamente.')
            return redirect('clientes:listar_clientes')

    else:

        formulario = ClienteForm()

    contexto = {
    'formulario': formulario,
    'titulo': 'Nuevo Cliente'
    }

    return render(
        request,
        'clientes/cliente_form.html',
        contexto
    )

def detalle_cliente(request, cliente_id):

    cliente = Cliente.objects.get(
        id=cliente_id
    )

    contexto = {
        'cliente': cliente
    }

    return render(
        request,
        'clientes/detalle_cliente.html',
        contexto
    )

def editar_cliente(request, cliente_id):

    cliente = Cliente.objects.get(
        id=cliente_id
    )

    if request.method == 'POST':

        formulario = ClienteForm(
            request.POST,
            instance=cliente
        )

        if formulario.is_valid():

            formulario.save()
            messages.success(request, 'Cliente actualizado exitosamente.')
            return redirect(
                'clientes:detalle_cliente',
                cliente_id=cliente.id
            )

    else:

        formulario = ClienteForm(
            instance=cliente
        )

    contexto = {
        'formulario': formulario,
        'titulo': 'Editar Cliente'
    }

    return render(
        request,
        'clientes/cliente_form.html',
        contexto
    )

def eliminar_cliente(request, cliente_id):

    cliente = Cliente.objects.get(
        id=cliente_id
    )

    if request.method == 'POST':

        cliente.delete()
        messages.success(request, 'Cliente eliminado exitosamente.')
        return redirect('clientes:listar_clientes')

    contexto = {
        'cliente': cliente
    }

    return render(
        request,
        'clientes/eliminar_cliente.html',
        contexto
    )