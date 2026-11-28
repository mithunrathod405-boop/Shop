from django.db.models import Q
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView,ListAPIView
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from .models import Product,Category
from .serializers import ProductSerializer,CategorySerializer
class CategoryListAPI(ListAPIView):
 permission_classes=[AllowAny]; serializer_class=CategorySerializer; queryset=Category.objects.filter(is_active=True)
class ProductListCreateAPI(ListCreateAPIView):
 serializer_class=ProductSerializer
 def get_permissions(self): return [AllowAny()] if self.request.method=='GET' else [IsAuthenticated()]
 def get_queryset(self):
  u=self.request.user
  if u.is_authenticated and (u.is_superuser or u.role=='admin'): qs=Product.objects.all()
  elif u.is_authenticated and u.role=='seller': qs=Product.objects.filter(seller=u)
  else: qs=Product.objects.filter(is_approved=True,is_active=True,stock__gt=0)
  p=self.request.query_params; term=p.get('search','').strip()
  if term: qs=qs.filter(Q(name__icontains=term)|Q(description__icontains=term))
  if p.get('category'): qs=qs.filter(category_id=p['category'])
  if p.get('min_price'): qs=qs.filter(price__gte=p['min_price'])
  if p.get('max_price'): qs=qs.filter(price__lte=p['max_price'])
  ordering={'newest':'-created_at','price_low':'price','price_high':'-price','name':'name'}.get(p.get('ordering','newest'),'-created_at')
  return qs.order_by(ordering)
 def perform_create(self,serializer):
  if self.request.user.role!='seller' or not self.request.user.is_seller_approved: raise PermissionDenied('Approved sellers only')
  serializer.save(seller=self.request.user,is_approved=False)
class ProductDetailAPI(RetrieveUpdateDestroyAPIView):
 serializer_class=ProductSerializer
 def get_queryset(self):
  u=self.request.user
  if u.is_authenticated and (u.is_superuser or u.role=='admin'): return Product.objects.all()
  if u.is_authenticated and u.role=='seller': return Product.objects.filter(seller=u)
  return Product.objects.filter(is_approved=True,is_active=True)
 def perform_update(self,serializer):
  if not (self.request.user.is_superuser or self.request.user.role=='admin' or serializer.instance.seller_id==self.request.user.id): raise PermissionDenied()
  serializer.save(is_approved=False)
 def perform_destroy(self,instance):
  if not (self.request.user.is_superuser or self.request.user.role=='admin' or instance.seller_id==self.request.user.id): raise PermissionDenied()
  instance.delete()
