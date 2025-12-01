from rest_framework import serializers
from .models import Product, InventoryMovement, StockAlert


class ProductSerializer(serializers.ModelSerializer):
    stock_status = serializers.CharField(source='get_stock_status', read_only=True)
    is_below_minimum = serializers.BooleanField()  # Removido o 'source'

    class Meta:
        model = Product
        fields = [
            'id', 'name', 'description', 'category', 'material', 'size', 
            'weight', 'unit', 'minimum_stock', 'current_stock', 
            'stock_status', 'is_below_minimum', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']



class ProductCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            'name', 'description', 'category', 'material', 'size', 
            'weight', 'unit', 'minimum_stock', 'current_stock'
        ]

    def validate_current_stock(self, value):
        """Valida que o estoque atual não seja negativo"""
        if value < 0:
            raise serializers.ValidationError("O estoque atual não pode ser negativo.")
        return value

    def validate_minimum_stock(self, value):
        """Valida que o estoque mínimo não seja negativo"""
        if value < 0:
            raise serializers.ValidationError("O estoque mínimo não pode ser negativo.")
        return value


class InventoryMovementSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_unit = serializers.CharField(source='product.unit', read_only=True)
    movement_type_display = serializers.CharField(source='get_movement_type_display', read_only=True)
    
    class Meta:
        model = InventoryMovement
        fields = [
            'id', 'product', 'product_name', 'product_unit', 'movement_type', 
            'movement_type_display', 'quantity', 'movement_date', 
            'responsible', 'notes', 'created_at'
        ]
        read_only_fields = ['created_at']

    def validate(self, data):
        # Se product_id foi passado, procurar o produto e atribuir ao campo 'product'
        product_id = data.get('product_id')
        if product_id:
            try:
                product = Product.objects.get(id=product_id)
                data['product'] = product  # Atribui o objeto product ao campo 'product'
            except Product.DoesNotExist:
                raise serializers.ValidationError({"product": "Produto não encontrado."})
        
        return data


class StockAlertSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    alert_type_display = serializers.CharField(source='get_alert_type_display', read_only=True)
    
    class Meta:
        model = StockAlert
        fields = [
            'id', 'product', 'product_name', 'alert_type', 'alert_type_display',
            'message', 'is_resolved', 'created_at', 'resolved_at'
        ]
        read_only_fields = ['created_at', 'resolved_at']


class ProductMovementSerializer(serializers.ModelSerializer):
    """Serializer para exibir movimentações na listagem de produtos"""
    movement_type_display = serializers.CharField(source='get_movement_type_display', read_only=True)
    
    class Meta:
        model = InventoryMovement
        fields = [
            'id', 'movement_type', 'movement_type_display', 'quantity', 
            'movement_date', 'responsible', 'notes'
        ]
        read_only_fields = ['movement_date']


class ProductDetailSerializer(serializers.ModelSerializer):
    """Serializer detalhado para produtos com movimentações"""
    stock_status = serializers.CharField(source='get_stock_status', read_only=True)
    is_below_minimum = serializers.BooleanField(source='is_below_minimum', read_only=True)
    movements = ProductMovementSerializer(source='movements', many=True, read_only=True)
    
    class Meta:
        model = Product
        fields = [
            'id', 'name', 'description', 'category', 'material', 'size', 
            'weight', 'unit', 'minimum_stock', 'current_stock', 
            'stock_status', 'is_below_minimum', 'movements', 
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']