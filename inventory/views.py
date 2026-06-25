# from django.shortcuts import render, redirect
from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from datetime import datetime


def home(request):
    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})


def add_product(request):
    if request.method == "POST":
        name = request.POST['name']
        quantity = request.POST['quantity']
        price = request.POST['price']

        Product.objects.create(
            name=name,
            quantity=quantity,
            price=price
        )
        return redirect('home')

    return render(request, 'add.html')

def update_product(request, id):
    product = get_object_or_404(Product, id=id)

    if request.method == "POST":
        product.name = request.POST['name']
        product.quantity = request.POST['quantity']
        product.price = request.POST['price']

        product.save()

        return redirect('home')

    return render(request, 'update.html', {'product': product})

# def delete_product(request, id):
#     product = Product.objects.get(id=id)
#     product.delete()
#     return redirect('home')
def delete_product(request, id):
    Product.objects.get(id=id).delete()
    return redirect('/')




# 📊 DASHBOARD (AJOUTÉ)
def dashboard(request):
    products = Product.objects.all()

    total_products = products.count()
    total_stock = 0
    total_value = 0

    for p in products:
        total_stock += p.quantity
        total_value += p.quantity * p.price

    return render(request, 'dashboard.html', {
        'total_products': total_products,
        'total_stock': total_stock,
        'total_value': total_value
    })

  

def export_pdf(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="stock.pdf"'

    pdf = canvas.Canvas(response)

     # 👉 Date et heure actuelles
    now = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    pdf.drawString(100, 820, "Gestion de Stock")
    pdf.drawString(100, 800, f"Date : {now}")

    y = 760

    for p in Product.objects.all():
        pdf.drawString(
            50,
            y,
            f"{p.name} - Qté: {p.quantity} - Prix: {p.price}"
        )
        y -= 20

    pdf.save()

    return response
  
        