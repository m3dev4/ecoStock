from rest_framework.views import Response
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from warehouse.models import WareHouse
from rest_framework.decorators import action

from .models import Product
from .serializers import ProductSerializer

from django.utils import timezone


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    @action(detail=True, methods=["post"])
    def move(self, request, pk=None):
        warehouse_id = request.data.get("warehouse")
        if warehouse_id is None:
            return Response(
                {"message": "Le champ warehouse est obligatoire"}, status=400
            )

        try:
            product = Product.objects.get(pk=pk)
        except Product.DoesNotExist:
            return Response({"message": "Produit introuvable"}, status=404)

        try:
            warehouse = WareHouse.objects.get(id=warehouse_id)
        except WareHouse.DoesNotExist:
            return Response({"message": "Magasin introuvable"}, status=404)

        if product.expiration_date < timezone.now().date():
            return Response(
                {"message": "Le déplacement ne peut pas s'effectuer car le produit est périmé"},
                status=400,
            )

        total_in_warehouse = (
            Product.objects.filter(warehouse=warehouse)
            .exclude(pk=product.pk)
            .count()
        )
        if hasattr(warehouse, "capacity") and total_in_warehouse >= warehouse.capacity:
            return Response(
                {
                    "message": f"Capacité du magasin '{warehouse}' atteinte "
                               f"({total_in_warehouse}/{warehouse.capacity})"
                },
                status=400,
            )

        product.warehouse = warehouse
        product.save()

        return Response({"message": "Produit déplacé avec succès"})
