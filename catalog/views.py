from django.db.models import Q
from django.shortcuts import render
from .models import Product


def home(request):
    query = request.GET.get("q", "").strip()
    category = request.GET.get("categoria", "").strip()
    products = Product.objects.filter(is_available=True)
    if query:
        products = products.filter(Q(name__icontains=query) | Q(variety__icontains=query))
    if category:
        products = products.filter(category=category)
    categories = Product.objects.filter(is_available=True).order_by("category").values_list("category", flat=True).distinct()
    return render(request, "catalog/home.html", {
        "products": products,
        "categories": categories,
        "selected_category": category,
        "query": query,
    })
