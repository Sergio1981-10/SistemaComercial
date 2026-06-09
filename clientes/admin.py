from django.contrib import admin

from .models import (
    Cliente,
    CuentaCorriente,
    CuentaCorrienteMovimiento
)


admin.site.register(Cliente)
admin.site.register(CuentaCorriente)
admin.site.register(CuentaCorrienteMovimiento)
