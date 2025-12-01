from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone
from .models import Product, InventoryMovement, StockAlert


@receiver(post_save, sender=InventoryMovement)
def create_stock_alert_on_movement(sender, instance, created, **kwargs):
    """
    Cria alertas automaticamente quando uma movimentação é salva
    """
    if created:
        product = instance.product
        
        # Alerta para estoque baixo
        if product.is_below_minimum():
            StockAlert.objects.get_or_create(
                product=product,
                alert_type='low_stock',
                defaults={
                    'message': f"Estoque de {product.name} abaixo do mínimo. "
                             f"Estoque atual: {product.current_stock}, "
                             f"Mínimo: {product.minimum_stock}",
                    'created_at': timezone.now()
                }
            )
        
        # Alerta para esgotamento total
        if product.current_stock == 0:
            StockAlert.objects.get_or_create(
                product=product,
                alert_type='out_of_stock',
                defaults={
                    'message': f"Produto {product.name} esgotado!",
                    'created_at': timezone.now()
                }
            )


@receiver(post_save, sender=Product)
def create_stock_alert_on_product_update(sender, instance, created, **kwargs):
    """
    Cria alertas quando um produto é atualizado e seu estoque fica abaixo do mínimo
    """
    if not created:  # Apenas para atualizações
        if instance.is_below_minimum():
            # Verifica se já existe um alerta ativo para este produto
            existing_alert = StockAlert.objects.filter(
                product=instance,
                alert_type='low_stock',
                is_resolved=False
            ).first()
            
            if not existing_alert:
                StockAlert.objects.create(
                    product=instance,
                    alert_type='low_stock',
                    message=f"Estoque de {instance.name} abaixo do mínimo. "
                           f"Estoque atual: {instance.current_stock}, "
                           f"Mínimo: {instance.minimum_stock}"
                )