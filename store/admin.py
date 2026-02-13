from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Producto, Venta

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'categoria', 'precio', 'stock', 'es_stock_bajo')
    list_filter = ('categoria',)

@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('producto', 'cantidad', 'total_venta', 'fecha')