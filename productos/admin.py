from django.contrib import admin

from .models import (
    Categoria,
    UnidadMedida,
    Producto,
    HistorialPrecio
)


admin.site.register(Categoria)
admin.site.register(UnidadMedida)
admin.site.register(Producto)
admin.site.register(HistorialPrecio)