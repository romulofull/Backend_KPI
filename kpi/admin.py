from django.contrib import admin
from .models import Cliente, Producto, Venta, Compra, Gasto

admin.site.register(Cliente)
admin.site.register(Producto)
admin.site.register(Venta)
admin.site.register(Compra)
admin.site.register(Gasto)