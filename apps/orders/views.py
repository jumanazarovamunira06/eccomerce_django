from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from apps.orders.cart import Cart
from apps.orders.forms import CheckoutForm
from apps.orders.models import Order, OrderItem
from apps.products.models import Product


def cart_detail(request):
    cart = Cart(request)
    return render(request, "orders/cart.html", {"cart_items": list(cart.items()), "total": cart.total})


@require_POST
def cart_add(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    quantity = max(int(request.POST.get("quantity", 1) or 1), 1)
    Cart(request).add(product.id, quantity)
    messages.success(request, f"«{product.name}» savatga qo'shildi")
    return redirect(request.POST.get("next") or "orders:cart")


@require_POST
def cart_update(request, product_id):
    try:
        quantity = int(request.POST.get("quantity", 0))
    except ValueError:
        quantity = 0
    Cart(request).set(product_id, quantity)
    return redirect("orders:cart")


@require_POST
def cart_remove(request, product_id):
    Cart(request).remove(product_id)
    return redirect("orders:cart")


@login_required
def checkout(request):
    cart = Cart(request)
    cart_items = list(cart.items())
    if not cart_items:
        messages.warning(request, "Savat bo'sh")
        return redirect("products:list")

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                order = form.save(commit=False)
                order.user = request.user
                order.total = cart.total
                order.save()
                OrderItem.objects.bulk_create([
                    OrderItem(order=order, product=item["product"],
                              price=item["product"].price, quantity=item["quantity"])
                    for item in cart_items
                ])
            cart.clear()
            messages.success(request, f"Buyurtma #{order.pk} qabul qilindi!")
            return redirect("orders:detail", pk=order.pk)
    else:
        user = request.user
        form = CheckoutForm(initial={"full_name": user.get_full_name() or user.username})

    return render(request, "orders/checkout.html",
                  {"form": form, "cart_items": cart_items, "total": cart.total})


@login_required
def order_list(request):
    orders = request.user.orders.prefetch_related("items__product")
    return render(request, "orders/order_list.html", {"orders": orders})


@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order.objects.prefetch_related("items__product"), pk=pk, user=request.user)
    return render(request, "orders/order_detail.html", {"order": order})
