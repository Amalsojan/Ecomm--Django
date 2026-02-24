from django.shortcuts import render,redirect
from .models import Cart, CartItem
from products.models import Product
from django.contrib import messages
from django.contrib.auth.decorators import login_required


# Create your views here.
def show_cart(request):
    user = request.user
    customer = user.customer_profile
    cart_obj,created = Cart.objects.get_or_create(
        owner=customer,
        order_status=Cart.CART_STAGE,
    )
    context = {'cart':cart_obj}
    return render(request, 'cart.html', context)

@login_required(login_url='account')
def add_to_cart(request):
    if request.method == 'POST':
        user = request.user
        customer = user.customer_profile
        product_id = request.POST.get('product_id')
        quantity = int(request.POST.get('quantity'))
        cart_obj,created = Cart.objects.get_or_create(
            owner=customer,
            order_status=Cart.CART_STAGE,
        )
        product = Product.objects.get(id=product_id)
        cart_item,created = CartItem.objects.get_or_create(
            product = product,
            cart = cart_obj,
        )
        if created:
            cart_item.quantity = quantity
        else:
            cart_item.quantity += quantity
        cart_item.save()

    return redirect('cart')


def remove_item_from_cart(request, cart_item_id):
    cart_item = CartItem.objects.get(id=cart_item_id)
    if cart_item:
        cart_item.delete()
    return redirect('cart')


def checkout(request):
    if request.method == 'POST':
        user = request.user
        customer = user.customer_profile
        total = float(request.POST.get('total'))
        cart_obj = Cart.objects.get(
            owner=customer,
            order_status=Cart.CART_STAGE,
        )
        if cart_obj:
            cart_obj.order_status = Cart.ORDER_CONFIRMED
            cart_obj.total_price = total
            cart_obj.save()
            status_message = f"Your order has been placed successfully. Total amount: ${total}"
            messages.success(request, status_message)

        else:
            messages.error(request, "No active cart found. Please add items to your cart before checking out.")
    return redirect('cart')

@login_required(login_url='account')
def view_orders(request):
    user = request.user
    customer = user.customer_profile
    all_orders = Cart.objects.filter(owner = customer).exclude(order_status = Cart.CART_STAGE).order_by('-created_at')
    context = {'orders': all_orders}
    return render(request, 'orders.html', context)