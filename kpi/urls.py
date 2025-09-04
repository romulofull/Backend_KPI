from django.urls import path
from .views import ClienteListCreateView, ProductoListCreateView, VentaListCreateView, CompraListCreateView, GastoListCreateView, KPIView

urlpatterns = [
    path("clientes/", ClienteListCreateView.as_view()),
    path("productos/", ProductoListCreateView.as_view()),
    path("ventas/", VentaListCreateView.as_view()),
    path("compras/", CompraListCreateView.as_view()),
    path("gastos/", GastoListCreateView.as_view()),
    path("kpis/", KPIView.as_view()), 
]
