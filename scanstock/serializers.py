from rest_framework import serializers
from .models import Product, StockMovement

class ProductSerializer(serializers.ModelSerializer):
    qr_code_url = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = ['id', 'name', 'sku', 'min_stock', 'current_stock', 'qr_code', 'qr_code_url', 'created_at']
        read_only_fields = ['id', 'qr_code', 'qr_code_url', 'created_at']

    def get_qr_code_url(self, obj):
        if obj.qr_code:
            return self.context['request'].build_absolute_uri(obj.qr_code.url)
        return None

class StockMovementSerializer(serializers.ModelSerializer):
    user_email = serializers.EmailField(source='user.email', read_only=True)
    class Meta:
        model = StockMovement
        fields = ['id', 'quantity', 'note', 'user_email', 'timestamp']