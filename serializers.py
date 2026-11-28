from rest_framework import serializers
from .models import Product,Category
class CategorySerializer(serializers.ModelSerializer):
 class Meta: model=Category; fields='__all__'
class ProductSerializer(serializers.ModelSerializer):
 seller_name=serializers.CharField(source='seller.username',read_only=True); category_name=serializers.CharField(source='category.name',read_only=True)
 class Meta: model=Product; fields=['id','seller','seller_name','category','category_name','name','description','price','stock','image','is_approved','is_active','created_at']; read_only_fields=['seller','seller_name','is_approved','created_at']
 def validate_price(self,v):
  if v<=0: raise serializers.ValidationError('Price must be positive')
  return v
