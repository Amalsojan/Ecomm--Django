from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    path('cart/', views.show_cart,name='cart'), 
    path('add-to-cart/', views.add_to_cart, name='add_to_cart'),
    path('remove-item/<int:cart_item_id>/', views.remove_item_from_cart, name='remove_item'),
    path('checkout/', views.checkout, name='checkout'),
    path('orders/', views.view_orders, name='view_orders'),
]