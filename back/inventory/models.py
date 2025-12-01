from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name='Nome do Produto')
    description = models.TextField(blank=True, verbose_name='Descrição')
    category = models.CharField(max_length=50, verbose_name='Categoria')
    material = models.CharField(max_length=50, blank=True, verbose_name='Material')
    size = models.CharField(max_length=20, blank=True, verbose_name='Tamanho')
    weight = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name='Peso (kg)')
    unit = models.CharField(max_length=20, verbose_name='Unidade de Medida')
    minimum_stock = models.IntegerField(default=0, verbose_name='Estoque Mínimo')
    current_stock = models.IntegerField(default=0, verbose_name='Estoque Atual')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Data de Criação')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Última Atualização')

    class Meta:
        ordering = ['name']
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'

    @property
    def is_below_minimum(self):
        return self.current_stock < self.minimum_stock

    def __str__(self):
        return f"{self.name} ({self.current_stock} {self.unit})"

    def is_below_minimum(self):
        """Verifica se o estoque atual está abaixo do mínimo"""
        return self.current_stock < self.minimum_stock

    def get_stock_status(self):
        """Retorna o status do estoque"""
        if self.current_stock == 0:
            return 'ESGOTADO'
        elif self.is_below_minimum():
            return 'ABAIXO DO MÍNIMO'
        else:
            return 'NORMAL'


class InventoryMovement(models.Model):
    MOVEMENT_TYPES = [
        ('entrada', 'Entrada'),
        ('saida', 'Saída'),
    ]

    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='movements', verbose_name='Produto')
    movement_type = models.CharField(max_length=10, choices=MOVEMENT_TYPES, verbose_name='Tipo de Movimentação')
    quantity = models.IntegerField(verbose_name='Quantidade')
    movement_date = models.DateTimeField(default=timezone.now, verbose_name='Data da Movimentação')
    responsible = models.CharField(max_length=100, verbose_name='Responsável')
    notes = models.TextField(blank=True, verbose_name='Observações')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Data de Registro')

    class Meta:
        ordering = ['-movement_date']
        verbose_name = 'Movimentação de Estoque'
        verbose_name_plural = 'Movimentações de Estoque'

    def __str__(self):
        return f"{self.product.name} - {self.get_movement_type_display()} - {self.quantity} {self.product.unit}"

    def save(self, *args, **kwargs):
        """Override save to update product stock"""
        is_new = self.pk is None
        
        if self.movement_type == 'entrada':
            self.product.current_stock += self.quantity
        elif self.movement_type == 'saida':
            if self.product.current_stock >= self.quantity:
                self.product.current_stock -= self.quantity
            else:
                raise ValueError(f"Estoque insuficiente para {self.product.name}. Disponível: {self.product.current_stock}, Solicitado: {self.quantity}")
        
        self.product.save()
        
        # Call the real save method
        super().save(*args, **kwargs)
        
        # Check for low stock alert after saving
        if self.product.is_below_minimum() and is_new:
            # This would typically trigger an alert system
            print(f"ALERTA: Estoque de {self.product.name} abaixo do mínimo! ({self.product.current_stock} < {self.product.minimum_stock})")


class StockAlert(models.Model):
    ALERT_TYPES = [
        ('low_stock', 'Estoque Baixo'),
        ('out_of_stock', 'Esgotado'),
    ]

    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='alerts', verbose_name='Produto')
    alert_type = models.CharField(max_length=20, choices=ALERT_TYPES, verbose_name='Tipo de Alerta')
    message = models.TextField(verbose_name='Mensagem')
    is_resolved = models.BooleanField(default=False, verbose_name='Resolvido')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Data do Alerta')
    resolved_at = models.DateTimeField(null=True, blank=True, verbose_name='Data de Resolução')

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Alerta de Estoque'
        verbose_name_plural = 'Alertas de Estoque'

    def __str__(self):
        return f"{self.product.name} - {self.get_alert_type_display()}"

    def resolve(self):
        """Marca o alerta como resolvido"""
        self.is_resolved = True
        self.resolved_at = timezone.now()
        self.save()