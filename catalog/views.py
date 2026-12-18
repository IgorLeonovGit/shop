from django.shortcuts import render, get_object_or_404
from catalog.models import Product, Contact


def home(request):
    products = Product.objects.all()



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
    products = get_object_or_404(Product, pk=pk)
    context = {
        "products": products
    }
    return render(request, "products_detail.html", context)