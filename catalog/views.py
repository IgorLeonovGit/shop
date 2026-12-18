from django.shortcuts import render, get_object_or_404
from catalog.models import Product, Contact


def home(request):
    products = Product.objects.order_by("-id")[:5]

    for product in products:
        print(product)

    context = {
        "products": products
    }

    return render(request, "home.html", context)

def contacts(request):
    contact = Contact.objects.first()

    context = {
        "contact": contact
    }

    return render(request, "contacts.html", context)


def products_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    context = {
        "product": product
    }
    return render(request, "products_detail.html", context)