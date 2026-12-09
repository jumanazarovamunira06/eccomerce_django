from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from apps.products.models import Product


def product_list(request):
    products = Product.objects.order_by("-create_at")
    q = request.GET.get("q", "").strip()
    if q:
        products = products.filter(Q(name__icontains=q) | Q(description__icontains=q))
    page = Paginator(products, 12).get_page(request.GET.get("page"))
    return render(request, "products/product_list.html", {"page": page, "q": q})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "products/product_detail.html", {"product": product})
