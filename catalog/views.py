from django.shortcuts import render
from catalog.models import Product



def home(request):
    products = Product.objects.order_by("-id")[:5]

    for product in products:
        print(product)

    context = {
        "products": products
    }

    return render(request, "home.html", context)

def contacts(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        print(f'You have new message from {name}({phone}): {message}')
    return render(request, 'contacts.html')
