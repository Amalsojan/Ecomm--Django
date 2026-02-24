from django.contrib import admin
from .models import Product
from  orders.models import Cart, CartItem

# Register your models here.
admin.site.register(Product)
admin.site.register(CartItem)