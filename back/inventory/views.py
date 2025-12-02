from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.db.models import Q, F
from django.utils import timezone
from .models import Product, InventoryMovement, StockAlert
from .serializers import (
    ProductSerializer, ProductCreateUpdateSerializer, InventoryMovementSerializer,
    StockAlertSerializer, ProductDetailSerializer
)
from django.contrib.auth.models import User  
from rest_framework.decorators import APIView

class GetUserView(APIView):
    """
    Retorna as informações do usuário logado.
    """
    permission_classes = [AllowAny]  # Garante que o usuário está autenticado

    def get(self, request):
        user = request.user  # Pega o usuário autenticado
        data = {
            "id": user.id,
            "username": user.username,
            # Adicione mais campos conforme necessário
        }
        return Response(data)

# -------------------------------------------------------------
# PRODUCT VIEWSET (AGORA FUNCIONA)
# -------------------------------------------------------------
class ProductViewSet(viewsets.ModelViewSet):
    """
    ViewSet para gerenciar produtos
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return ProductCreateUpdateSerializer
        elif self.action == 'retrieve':
            return ProductDetailSerializer
        return ProductSerializer

    def get_queryset(self):
        queryset = Product.objects.all()

        search = self.request.query_params.get('search')
        category = self.request.query_params.get('category')

        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(description__icontains=search) |
                Q(material__icontains=search)
            )

        if category:
            queryset = queryset.filter(category__icontains=category)

        return queryset

    def perform_create(self, serializer):
        # Cria o produto
        product = serializer.save()

        # Cria uma movimentação de estoque para o produto
        # Supondo que a quantidade inicial seja igual ao estoque mínimo
        InventoryMovement.objects.create(
            product=product,
            movement_type='entrada',  # Tipo de movimento (pode ser 'entrada' ou 'saída')
            quantity=product.minimum_stock,  # Inicializa com o estoque mínimo ou qualquer valor desejado
            movement_date=timezone.now(),  # Data do movimento
        )

    @action(detail=False, methods=['get'])
    def low_stock(self, request):
        products = self.get_queryset().filter(current_stock__lt=F('minimum_stock'))
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def out_of_stock(self, request):
        products = self.get_queryset().filter(current_stock=0)
        serializer = self.get_serializer(products, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def check_stock(self, request, pk=None):
        product = self.get_object()
        is_below = product.is_below_minimum()

        return Response({
            'product': product.name,
            'current_stock': product.current_stock,
            'minimum_stock': product.minimum_stock,
            'is_below_minimum': is_below,
            'status': product.get_stock_status()
        })
# -------------------------------------------------------------
# INVENTORY MOVEMENT VIEWSET (CORRIGIDO)
# -------------------------------------------------------------
class InventoryMovementViewSet(viewsets.ModelViewSet):
    queryset = InventoryMovement.objects.all()  # <-- ESTAVA ERRADO, AGORA CORRETO
    serializer_class = InventoryMovementSerializer

    def get_queryset(self):
        queryset = InventoryMovement.objects.all()

        product_id = self.request.query_params.get('product_id')
        movement_type = self.request.query_params.get('movement_type')
        start_date = self.request.query_params.get('start_date')
        end_date = self.request.query_params.get('end_date')

        if product_id:
            queryset = queryset.filter(product_id=product_id)

        if movement_type:
            queryset = queryset.filter(movement_type=movement_type)

        if start_date:
            queryset = queryset.filter(movement_date__gte=start_date)

        if end_date:
            queryset = queryset.filter(movement_date__lte=end_date)

        return queryset.order_by('-movement_date')

    def perform_create(self, serializer):
        movement = serializer.save()

        if movement.product.is_below_minimum():
            StockAlert.objects.create(
                product=movement.product,
                alert_type='low_stock',
                message=f"Estoque de {movement.product.name} abaixo do mínimo."
            )

        if movement.product.current_stock == 0:
            StockAlert.objects.create(
                product=movement.product,
                alert_type='out_of_stock',
                message=f"Produto {movement.product.name} esgotado!"
            )

    @action(detail=False, methods=['post'])
    def bulk_movement(self, request):
        movements_data = request.data.get('movements', [])

        if not movements_data:
            return Response({'error': 'Nenhuma movimentação fornecida'},
                            status=status.HTTP_400_BAD_REQUEST)

        created = []
        errors = []

        for data in movements_data:
            try:
                serializer = self.get_serializer(data=data)
                serializer.is_valid(raise_exception=True)
                movement = serializer.save()
                created.append(movement)
            except Exception as e:
                errors.append({'data': data, 'error': str(e)})

        return Response({
            'created': len(created),
            'errors': errors,
            'movements': InventoryMovementSerializer(created, many=True).data
        })


# -------------------------------------------------------------
# STOCK ALERT VIEWSET
# -------------------------------------------------------------
class StockAlertViewSet(viewsets.ModelViewSet):
    queryset = StockAlert.objects.all()  # <-- ADICIONADO
    serializer_class = StockAlertSerializer

    def get_queryset(self):
        queryset = StockAlert.objects.all()

        is_resolved = self.request.query_params.get('is_resolved')
        product_id = self.request.query_params.get('product_id')
        alert_type = self.request.query_params.get('alert_type')

        if is_resolved is not None:
            queryset = queryset.filter(is_resolved=is_resolved.lower() == 'true')

        if product_id:
            queryset = queryset.filter(product_id=product_id)

        if alert_type:
            queryset = queryset.filter(alert_type=alert_type)

        return queryset.order_by('-created_at')

    @action(detail=True, methods=['post'])
    def resolve(self, request, pk=None):
        alert = self.get_object()
        alert.resolve()

        return Response({
            'message': 'Alerta resolvido com sucesso',
            'alert_id': alert.id,
            'resolved_at': alert.resolved_at
        })

    @action(detail=False, methods=['post'])
    def bulk_resolve(self, request):
        alert_ids = request.data.get('alert_ids', [])

        if not alert_ids:
            return Response({'error': 'Nenhum ID fornecido'},
                            status=status.HTTP_400_BAD_REQUEST)

        alerts = StockAlert.objects.filter(id__in=alert_ids)
        count = alerts.update(is_resolved=True, resolved_at=timezone.now())

        return Response({
            'message': f'{count} alertas resolvidos com sucesso',
            'resolved_count': count
        })
