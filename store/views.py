from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Cart, Order


def home(request):
    products = Product.objects.all()
    return render(request, 'index.html', {
        'products': products
    })

def products(request):
    products = Product.objects.all()

    return render(request, 'products.html', {
        'products': products
    })

def add_cart(request, id):
    product = get_object_or_404(Product, id=id)

    cart_item, created = Cart.objects.get_or_create(product=product)

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')


def cart(request):
    items = Cart.objects.all()

    total = 0

    for item in items:
        item.subtotal = item.product.price * item.quantity
        total += item.subtotal

    return render(request, "cart.html", {
        "items": items,
        "total": total,
    })


def place_order(request):
    items = Cart.objects.all()

    total = sum(item.product.price * item.quantity for item in items)

    Order.objects.create(
        customer_name="Customer",
        email="customer@gmail.com",
        total_price=total
    )

    items.delete()

    return render(request, 'success.html')