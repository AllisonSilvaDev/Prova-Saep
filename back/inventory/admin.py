from django.contrib import admin
from .models import Product, InventoryMovement, StockAlert


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'current_stock', 'minimum_stock', 'get_stock_status', 'unit', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['name', 'description', 'material']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('name', 'description', 'category', 'unit')
        }),
        ('Especificações', {
            'fields': ('material', 'size', 'weight')
        }),
        ('Controle de Estoque', {
            'fields': ('current_stock', 'minimum_stock')
        }),
        ('Datas', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(InventoryMovement)
class InventoryMovementAdmin(admin.ModelAdmin):
    list_display = ['product', 'movement_type', 'quantity', 'movement_date', 'responsible']
    list_filter = ['movement_type', 'movement_date']
    search_fields = ['product__name', 'responsible', 'notes']
    readonly_fields = ['created_at']
    date_hierarchy = 'movement_date'
    fieldsets = (
        ('Movimentação', {
            'fields': ('product', 'movement_type', 'quantity', 'movement_date')
        }),
        ('Responsável e Observações', {
            'fields': ('responsible', 'notes')
        }),
        ('Registro', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        })
    )


@admin.register(StockAlert)
class StockAlertAdmin(admin.ModelAdmin):
    list_display = ['product', 'alert_type', 'is_resolved', 'created_at', 'resolved_at']
    list_filter = ['alert_type', 'is_resolved', 'created_at']
    search_fields = ['product__name', 'message']
    readonly_fields = ['created_at', 'resolved_at']
    actions = ['mark_as_resolved']
    
    def mark_as_resolved(self, request, queryset):
        for alert in queryset:
            alert.resolve()
        self.message_user(request, f"{queryset.count()} alertas marcados como resolvidos.")
    mark_as_resolved.short_description = "Marcar alertas selecionados como resolvidos"
    
    fieldsets = (
        ('Alerta', {
            'fields': ('product', 'alert_type', 'message')
        }),
        ('Status', {
            'fields': ('is_resolved', 'created_at', 'resolved_at')
        })
    )