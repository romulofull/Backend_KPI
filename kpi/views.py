from datetime import datetime
from django.db.models import Sum, F
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics
from .models import Cliente, Producto, Venta, Compra, Gasto
from .serializers import ClienteSerializer, ProductoSerializer, VentaSerializer, CompraSerializer, GastoSerializer

class ClienteListCreateView(generics.ListCreateAPIView):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer

class ProductoListCreateView(generics.ListCreateAPIView):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer

class VentaListCreateView(generics.ListCreateAPIView):
    queryset = Venta.objects.all()
    serializer_class = VentaSerializer

class CompraListCreateView(generics.ListCreateAPIView):
    queryset = Compra.objects.all()
    serializer_class = CompraSerializer

class GastoListCreateView(generics.ListCreateAPIView):
    queryset = Gasto.objects.all()
    serializer_class = GastoSerializer


class KPIView(APIView):
    def get(self, request):
        start_date = request.query_params.get("start_date")
        end_date = request.query_params.get("end_date")

        ventas = Venta.objects.all()
        compras = Compra.objects.all()
        gastos = Gasto.objects.all()

        if start_date and end_date:
            try:
                start_date = datetime.strptime(start_date, "%Y-%m-%d").date()
                end_date = datetime.strptime(end_date, "%Y-%m-%d").date()

                ventas = ventas.filter(fecha__range=[start_date, end_date])
                compras = compras.filter(fecha__range=[start_date, end_date])
                gastos = gastos.filter(fecha__range=[start_date, end_date])
            except:
                return Response({"error": "Formato de fecha inválido, use YYYY-MM-DD"}, status=400)

        ingresos = ventas.aggregate(total=Sum(F("cantidad") * F("precio_unitario")))["total"] or 0
        costos = compras.aggregate(total=Sum(F("cantidad") * F("costo_unitario")))["total"] or 0
        gastos_total = gastos.aggregate(total=Sum("monto"))["total"] or 0
        utilidad = ingresos - (costos + gastos_total)

        kpis = {
            "ingresos": ingresos,
            "costos": costos,
            "gastos": gastos_total,
            "utilidad": utilidad,
            "margen_utilidad": (utilidad / ingresos * 100) if ingresos > 0 else 0,
            "margen_bruto": ((ingresos - costos) / ingresos * 100) if ingresos > 0 else 0,
            "margen_neto": (utilidad / ingresos * 100) if ingresos > 0 else 0,
            "roi": (utilidad / (costos + gastos_total) * 100) if (costos + gastos_total) > 0 else 0,
            "gastos_ratio": (gastos_total / ingresos * 100) if ingresos > 0 else 0,
            "punto_equilibrio": costos + gastos_total,
            "eficiencia_compras": (costos / ingresos * 100) if ingresos > 0 else 0,
            "flujo_operativo": ingresos - (costos + gastos_total),

        }

        return Response(kpis)



