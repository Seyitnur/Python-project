from django.shortcuts import render, redirect
from sliders.models import *
from sliders.forms import *

def list_slider(request):

    slider = Slider.objects.all()

    context = {
        'slider':slider,
    }

    return render(request, 'admin_panel/sliders/list_slider.html', context)

def add_slider(request):

    form = SliderForm()

    context = {
        'form':form,
    }

    return render(request, 'admin_panel/sliders/add_slider.html', context)

def save_slider(request):
    form = SliderForm(request.POST, request.FILES)
    form.save()
    return redirect('/admin_panel/list_slider/')

def edit_slider(request, i):
    slider = Slider.objects.get(id=i)

    form = SliderForm(instance=slider)

    context = {
        'form':form,
        'i':i,
    }

    return render(request, 'admin_panel/sliders/edit_slider.html', context)

def update_slider(request, i):
    slider = Slider.objects.get(id=i)
    form = SliderForm(request.POST, instance=slider)
    form.save()
    return redirect('/admin_panel/list_slider/')

def delete_slider(request, i):
    slider = Slider.objects.get(id=i)
    slider.delete()
    return redirect('/admin_panel/list_slider/')

def list_collection(request):

    collection = Collection.objects.all()

    context = {
        'collection':collection,
    }

    return render(request, 'admin_panel/collections/list_collection.html', context)

def add_collection(request):

    form = CollectionForm()

    context = {
        'form':form,
    }

    return render(request, 'admin_panel/collections/add_collection.html', context)

def save_collection(request):
    form = CollectionForm(request.POST, request.FILES)
    form.save()
    return redirect('/admin_panel/list_collection/')

def edit_collection(request, i):
    collection = Collection.objects.get(id=i)

    form = CollectionForm(instance=collection)

    context = {
        'form':form,
        'i':i,
    }

    return render(request, 'admin_panel/collections/edit_collection.html', context)

def update_collection(request, i):
    collection = Collection.objects.get(id=i)
    form = CollectionForm(request.POST, instance=collection)
    form.save()
    return redirect('/admin_panel/list_collection/')

def delete_collection(request, i):
    collection = Collection.objects.get(id=i)
    collection.delete()
    return redirect('/admin_panel/list_collection/')
