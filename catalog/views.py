from django.shortcuts import render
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
