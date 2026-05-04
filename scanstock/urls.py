from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, StockMovementViewSet

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')

urlpatterns = [
    path('', include(router.urls)),
    # Mouvements nichés : /products/{product_pk}/movements/
    path('products/<uuid:product_pk>/movements/', StockMovementViewSet.as_view({'get': 'list', 'post': 'create'}), name='product-movements'),
]