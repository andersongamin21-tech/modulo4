from django.urls import path
from . import views

urlpatterns = [
    # Solo la ruta del Dashboard
    path('', views.panel_principal, name='home'),
]