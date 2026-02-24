from django.contrib import admin
from .models import Cart, CartItem

# Register your models here.
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'owner', 'total_price', 'order_status', 'created_at')
    list_filter = ('order_status', 'owner')
    search_fields = ('owner','id')

admin.site.register(Cart, CartAdmin)
