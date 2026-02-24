from django.db import models
from customers.models import Customer
from products.models import Product

# Create your models here.

class Cart(models.Model):
    owner = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True, blank=True, related_name='carts')
    LIVE =1
    DELETE =0
    DELETE_CHOICES = ((LIVE, 'Live'),(DELETE, 'Delete'),)
    delete_status = models.IntegerField(choices=DELETE_CHOICES, default=LIVE)
    CART_STAGE =0
    ORDER_CONFIRMED = 1
    ORDER_PROCESSED =2
    ORDER_DELIVERED =3
    STATUS_CHOICE = ((ORDER_CONFIRMED, 'Order Confirmed'),(ORDER_PROCESSED, 'Order Processed'),(ORDER_DELIVERED, 'Order Delivered'))
    total_price = models.FloatField(default=0.0)
    order_status = models.IntegerField(choices=STATUS_CHOICE, default=CART_STAGE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Cart of {self.owner.name} - Id: {self.id}"

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL,null=True, related_name='cart_items')
    quantity = models.PositiveIntegerField(default=1)
