from django.db import models

# Create your models here.
from django.db import models
from django.utils import timezone

class Producto(models.Model):
    CATEGORIAS = [
        ('LAP', 'Laptops'),
        ('PER', 'Periféricos'),
        ('COM', 'Componentes'),
    ]
    
    nombre = models.CharField(max_length=200)
    categoria = models.CharField(max_length=3, choices=CATEGORIAS)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    imagen_url = models.URLField(blank=True, null=True) # Opcional para fotos

    def __str__(self):
        return self.nombre

    # Lógica de negocio en el modelo: Saber si es stock bajo
    def es_stock_bajo(self):
        return self.stock < 5

class Venta(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.IntegerField()
    total_venta = models.DecimalField(max_digits=10, decimal_places=2, editable=False)
    fecha = models.DateTimeField(default=timezone.now)

    # Lógica automática: Calcular total al guardar
    def save(self, *args, **kwargs):
        self.total_venta = self.producto.precio * self.cantidad
        super().save(*args, **kwargs)
        
    def __str__(self):
        return f"Venta de {self.producto.nombre}"