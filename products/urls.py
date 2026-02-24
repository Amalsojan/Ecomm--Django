from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
from . import views

urlpatterns = [
    path('', views.home,name='home'),
    path('products_list/', views.list_products,name = 'products_list'),
    path('product_details/<int:pk>/', views.detail_product,name = 'product_details'),
]