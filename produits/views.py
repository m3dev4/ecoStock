from time import timezone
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
        product = Product.objects.get(pk=pk)
        warehouse_id = request.data["warehouse"]
        warehouse = WareHouse.objects.get(id=warehouse_id)

        if warehouse_id is None:
            return Response(
                {"message": "Le champ warehouse est obligatoir"}, status=400
            )

        if product.expiration_date < timezone.now().date():
            return Response(
                {
                    "message": "Le déplacement ne pourra pas s'effecter car la date est expirer"
                },
                status=400,
            )

        product.warehouse = warehouse
        product.save()

        return Response({"message": "Produit déplacé"})
