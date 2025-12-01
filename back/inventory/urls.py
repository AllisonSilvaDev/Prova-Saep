from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'products', views.ProductViewSet)
router.register(r'movements', views.InventoryMovementViewSet)
router.register(r'alerts', views.StockAlertViewSet)

urlpatterns = [
    path('', include(router.urls)),
]