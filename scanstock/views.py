from rest_framework import viewsets, permissions
from .models import Product, StockMovement
from .serializers import ProductSerializer, StockMovementSerializer
from .permissions import IsOwnerOrReadOnly, IsEmployeeOrOwner
from core.permissions import IsSameOrganization

class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly, IsSameOrganization]

    def get_queryset(self):
        return Product.objects.filter(organization=self.request.user.organization)

    def perform_create(self, serializer):
        serializer.save(organization=self.request.user.organization)

class StockMovementViewSet(viewsets.ModelViewSet):
    serializer_class = StockMovementSerializer
    permission_classes = [permissions.IsAuthenticated, IsEmployeeOrOwner]

    def get_queryset(self):
        product_id = self.kwargs.get('product_pk')
        return StockMovement.objects.filter(
            product__id=product_id,
            product__organization=self.request.user.organization
        )

    def perform_create(self, serializer):
        product_id = self.kwargs.get('product_pk')
        product = Product.objects.get(id=product_id, organization=self.request.user.organization)
        serializer.save(product=product, user=self.request.user)
        # Mise à jour automatique du stock
        product.current_stock += serializer.validated_data['quantity']
        product.save()