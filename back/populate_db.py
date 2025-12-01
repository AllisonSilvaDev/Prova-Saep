#!/usr/bin/env python
"""
Script para popular o banco de dados com dados iniciais
"""

import os
import django
from django.core.management import execute_from_command_line

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'inventory_system.settings')
django.setup()

from django.contrib.auth.models import User
from inventory.models import Product, InventoryMovement, StockAlert

def create_users():
    """Criar usuários iniciais"""
    print("Criando usuários...")
    
    # Criar usuário admin
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123'
        )
        print("✓ Usuário admin criado")
    
    # Criar usuário do almoxarifado
    if not User.objects.filter(username='almoxarifado').exists():
        User.objects.create_user(
            username='almoxarifado',
            email='almoxarifado@example.com',
            password='almoxarifado123'
        )
        print("✓ Usuário almoxarifado criado")

def create_products():
    """Criar produtos iniciais"""
    print("Criando produtos...")
    
    products_data = [
        {
            'name': 'Martelo de Borracha',
            'description': 'Martelo com cabeça de borracha e cabo de madeira',
            'category': 'Martelos',
            'material': 'Borracha/Madeira',
            'size': '300g',
            'weight': 0.3,
            'unit': 'unidade',
            'minimum_stock': 5,
            'current_stock': 15,
        },
        {
            'name': 'Martelo de Aço',
            'description': 'Martelo com cabeça e cabo de aço',
            'category': 'Martelos',
            'material': 'Aço',
            'size': '500g',
            'weight': 0.5,
            'unit': 'unidade',
            'minimum_stock': 3,
            'current_stock': 8,
        },
        {
            'name': 'Chave de Fenda Isolante',
            'description': 'Chave de fenda com revestimento isolante',
            'category': 'Chaves de Fenda',
            'material': 'Aço/Plástico',
            'size': '150mm',
            'weight': 0.1,
            'unit': 'unidade',
            'minimum_stock': 10,
            'current_stock': 25,
        },
        {
            'name': 'Chave de Fenda Ponta Magnética',
            'description': 'Chave de fenda com ponta magnética',
            'category': 'Chaves de Fenda',
            'material': 'Aço',
            'size': '100mm',
            'weight': 0.08,
            'unit': 'unidade',
            'minimum_stock': 8,
            'current_stock': 12,
        },
        {
            'name': 'Alicate Universal',
            'description': 'Alicate multiuso com diversas funções',
            'category': 'Alicates',
            'material': 'Aço',
            'size': '200mm',
            'weight': 0.2,
            'unit': 'unidade',
            'minimum_stock': 6,
            'current_stock': 18,
        },
        {
            'name': 'Serra Manual',
            'description': 'Serra para madeira com lâmina afiada',
            'category': 'Serras',
            'material': 'Aço/Madeira',
            'size': '300mm',
            'weight': 0.4,
            'unit': 'unidade',
            'minimum_stock': 2,
            'current_stock': 5,
        },
    ]
    
    for product_data in products_data:
        if not Product.objects.filter(name=product_data['name']).exists():
            Product.objects.create(**product_data)
            print(f"✓ Produto criado: {product_data['name']}")

def create_movements():
    """Criar movimentações iniciais"""
    print("Criando movimentações...")
    
    movements_data = [
        {
            'product': Product.objects.get(name='Martelo de Borracha'),
            'movement_type': 'entrada',
            'quantity': 20,
            'movement_date': '2024-12-01 09:00:00',
            'responsible': 'Fornecedor ABC',
            'notes': 'Compra mensal',
        },
        {
            'product': Product.objects.get(name='Martelo de Borracha'),
            'movement_type': 'saida',
            'quantity': 5,
            'movement_date': '2024-12-02 14:30:00',
            'responsible': 'João Silva',
            'notes': 'Uso na linha de produção',
        },
        {
            'product': Product.objects.get(name='Martelo de Aço'),
            'movement_type': 'entrada',
            'quantity': 10,
            'movement_date': '2024-12-01 10:00:00',
            'responsible': 'Fornecedor XYZ',
            'notes': 'Compra de emergência',
        },
        {
            'product': Product.objects.get(name='Chave de Fenda Isolante'),
            'movement_type': 'entrada',
            'quantity': 30,
            'movement_date': '2024-12-01 08:30:00',
            'responsible': 'Fornecedor ABC',
            'notes': 'Estoque padrão',
        },
        {
            'product': Product.objects.get(name='Alicate Universal'),
            'movement_type': 'saida',
            'quantity': 2,
            'movement_date': '2024-12-03 11:15:00',
            'responsible': 'Maria Santos',
            'notes': 'Manutenção preventiva',
        },
    ]
    
    for movement_data in movements_data:
        if not InventoryMovement.objects.filter(
            product=movement_data['product'],
            movement_date=movement_data['movement_date']
        ).exists():
            InventoryMovement.objects.create(**movement_data)
            print(f"✓ Movimentação criada: {movement_data['product'].name} - {movement_data['movement_type']}")

def create_alerts():
    """Criar alertas iniciais"""
    print("Criando alertas...")
    
    # Criar alerta para produto abaixo do mínimo
    product_below_min = Product.objects.get(name='Alicate Universal')
    if not StockAlert.objects.filter(product=product_below_min, is_resolved=False).exists():
        StockAlert.objects.create(
            product=product_below_min,
            alert_type='low_stock',
            message=f"Estoque de {product_below_min.name} abaixo do mínimo. "
                   f"Estoque atual: {product_below_min.current_stock}, "
                   f"Mínimo: {product_below_min.minimum_stock}"
        )
        print(f"✓ Alerta criado para: {product_below_min.name}")

def main():
    """Função principal"""
    print("Iniciando população do banco de dados...")
    print("=" * 50)
    
    try:
        create_users()
        create_products()
        create_movements()
        create_alerts()
        
        print("=" * 50)
        print("✅ Banco de dados populado com sucesso!")
        print("\nDados de acesso:")
        print("Admin: admin / admin123")
        print("Almoxarifado: almoxarifado / almoxarifado123")
        
    except Exception as e:
        print(f"❌ Erro ao popular o banco de dados: {e}")
        raise

if __name__ == '__main__':
    main()