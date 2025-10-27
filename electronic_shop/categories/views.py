from django.shortcuts import render, redirect
from categories.models import *
from categories.forms import *

def list_category(request):

    category = Category.objects.all()

    context = {
        'category':category,
    }
    return render(request, 'admin_panel/categories/list_category.html', context)

def add_category(request):

    form = CategoryForm()

    context = {
        'form':form,
    }

    return render(request, 'admin_panel/categories/add_category.html', context)

def save_category(request):
    form = CategoryForm(request.POST)
    form.save()
    return redirect('/admin_panel/list_category/')

def edit_category(request, i):
    category = Category.objects.get(id=i)

    form = CategoryForm(instance=category)

    context = {
        'form':form,
        'i':i,
    }

    return render(request, 'admin_panel/categories/edit_category.html', context)

def update_category(request, i):
    category = Category.objects.get(id=i)
    form = CategoryForm(request.POST, instance=category)
    form.save()
    return redirect('/admin_panel/list_category/')

def delete_category(request, i):
    category = Category.objects.get(id=i)
    category.delete()
    return redirect('/admin_panel/list_category/')

def list_subcategory(request):

    subcategory = SubCategory.objects.all()

    context = {
        'subcategory':subcategory,
    }
    return render(request, 'admin_panel/subcategories/list_subcategory.html', context)

def add_subcategory(request):

    form = SubCategoryForm()

    context = {
        'form':form,
    }

    return render(request, 'admin_panel/subcategories/add_subcategory.html', context)

def save_subcategory(request):
    form = SubCategoryForm(request.POST)
    form.save()
    return redirect('/admin_panel/list_subcategory/')

def edit_subcategory(request, i):
    subcategory = SubCategory.objects.get(id=i)

    form = SubCategoryForm(instance=subcategory)

    context = {
        'form':form,
        'i':i,
    }

    return render(request, 'admin_panel/subcategories/edit_subcategory.html', context)

def update_subcategory(request, i):
    subcategory = SubCategory.objects.get(id=i)
    form = SubCategoryForm(request.POST, instance=subcategory)
    form.save()
    return redirect('/admin_panel/list_subcategory/')

def delete_subcategory(request, i):
    subcategory = SubCategory.objects.get(id=i)
    subcategory.delete()
    return redirect('/admin_panel/list_subcategory/')