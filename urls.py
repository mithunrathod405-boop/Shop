from django.urls import path
from .views import CategoryListAPI,ProductListCreateAPI,ProductDetailAPI
urlpatterns=[path('categories/',CategoryListAPI.as_view()),path('',ProductListCreateAPI.as_view(),name='product-list'),path('<int:pk>/',ProductDetailAPI.as_view())]
