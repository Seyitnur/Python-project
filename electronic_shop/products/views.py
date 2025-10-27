from django.shortcuts import render, redirect
from products.models import *
from products.forms import *

def list_product(request):

    product = Product.objects.all()

    context = {
        'product':product,
    }
    return render(request, 'admin_panel/products/list_product.html', context)

def add_product(request):

    form = ProductForm()

    context = {
        'form':form,
    }

    return render(request, 'admin_panel/products/add_product.html', context)

def save_product(request):
    form = ProductForm(request.POST, request.FILES)
    form.save()
    return redirect('/admin_panel/list_product/')

def edit_product(request, i):
    product = Product.objects.get(id=i)

    form = ProductForm(instance=product)

    context = {
        'form':form,
        'i':i,
    }

    return render(request, 'admin_panel/products/edit_product.html', context)

def update_product(request, i):
    product = Product.objects.get(id=i)
    form = ProductForm(request.POST, instance=product)
    form.save()
    return redirect('/admin_panel/list_product/')

def delete_product(request, i):
    product = Product.objects.get(id=i)
    product.delete()
    return redirect('/admin_panel/list_product/')
