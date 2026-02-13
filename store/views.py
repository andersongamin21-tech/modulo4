from django.shortcuts import render
from django.db.models import Sum
from .models import Producto, Venta

def panel_principal(request):
    # 1. Obtener datos
    # Ordenamos por stock para que los agotados salgan primero
    inventario = Producto.objects.all().order_by('stock')
    
    # Traemos las últimas 6 ventas
    ventas_recientes = Venta.objects.all().order_by('-fecha')[:6]

    # 2. Calcular KPIs (Usando 'total_venta' como pide tu base de datos)
    resultado_suma = Venta.objects.aggregate(Sum('total_venta'))
    ingresos_totales = resultado_suma['total_venta__sum'] or 0
    
    total_productos = Producto.objects.count()
    alertas_stock = Producto.objects.filter(stock__lt=5).count()

    context = {
        'inventario': inventario,
        'ventas': ventas_recientes,
        'kpi_dinero': ingresos_totales,
        'kpi_stock': total_productos,
        'kpi_alertas': alertas_stock
    }
    
    return render(request, 'store/tecnology.html', context)