# niveles/urls.py
from django.urls import path
from . import views 

urlpatterns = [
    path('', views.menu_principal, name='menu_principal'),
    path('nivel/<int:numero_nivel>/', views.jugar_nivel, name='ruta_jugar_nivel'),
]