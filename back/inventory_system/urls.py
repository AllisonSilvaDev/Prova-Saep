"""
URL configuration for inventory_system project.
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,  # opcional, mas é legal ter
)

urlpatterns = [
    path('admin/', admin.site.urls),
    

    # Login/logout da interface do DRF (opcional, só pra navegação no browser)
    path('api/auth/', include('rest_framework.urls')),

    # JWT - obter e renovar token
    path('api/auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/auth/token/verify/', TokenVerifyView.as_view(), name='token_verify'),  # opcional

    # Redireciona raiz para /api/
    path('', RedirectView.as_view(url='/api/', permanent=True)),

    # Suas rotas da app inventory
    path('api/', include('inventory.urls')),
]
