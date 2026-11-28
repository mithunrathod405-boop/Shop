from django.contrib import admin
from .models import Product, Category

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'seller', 'price', 'stock', 'is_approved', 'is_active')
    list_filter = ('is_approved', 'is_active')
    actions = ['approve_products']

    @admin.action(description='Approve selected products')
    def approve_products(self, request, queryset):
        queryset.update(is_approved=True)

admin.site.register(Category)
