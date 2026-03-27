from product.models import Product
from rest_framework import serializers


class ProductSerializer(serializers.ModelSerializer):
    in_stock = serializers.SerializerMethodField()

    def get_in_stock(self, obj):
        return obj.stock > 0

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'stock', 'in_stock', 'created_at']