from django.shortcuts import render, redirect
from carts.models import *
from carts.forms import *

def list_order(request):

    order = Order.objects.all().order_by('-created_at')

    context = {
        'order':order,
    }
    return render(request, 'admin_panel/orders/list_order.html', context)

def info_order(request, i):

    order = Order.objects.get(id=i)
    form = OrderStatusForm(instance=order)

    context = {
        'order':order,
        'form':form,
    }

    return render(request, 'admin_panel/orders/info_order.html', context)

def save_order_status(request, i):

    order = Order.objects.get(id=i)
    form = OrderStatusForm(request.POST, instance=order)
    form.save()

    return redirect('/admin_panel/')
