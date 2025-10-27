from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from profiles.models import *
from carts.models import *
from products.models import *
from message.models import *

from admin_panel.forms import *
from carts.forms import *

@login_required(login_url='/admin_panel/login/')
def index(request):

    product = Product.objects.all()
    order = Order.objects.all().order_by('-created_at')
    cart = Cart.objects.all()
    users = User.objects.all()
    message = Message.objects.all()

    total_revenue = 0

    for i in order:
        total_revenue += i.cart.total_pay()

    context = {
        'product':product,
        'order':order,
        'total_revenue':total_revenue,
        'users':users,
        'message':message,
    }

    return render(request, 'admin_panel/index.html', context)

def login_u(request):
    form = LoginForm()

    context = {
        'form':form,
    }

    return render(request, 'admin_panel/login.html', context)

def register(request):
    form = RegisterForm()

    context = {
        'form':form,
    }
    
    return render(request, 'admin_panel/register.html', context)

def register_user(request):
    form = RegisterForm(request.POST)
    if form.is_valid():
        user = form.save()
        profile = Profile(user=user).save()
        login(request, user)
        return redirect('/admin_panel/')
    context = {'form':form}
    return render(request, 'admin_panel/register.html', context)

def login_user(request):
    form = LoginForm(request, request.POST)
    if form.is_valid():
        uname = request.POST.get('username')
        pas = request.POST.get('password')
        user = authenticate(username = uname, password = pas)
        if user is not None:
            login(request, user)
            return redirect('/admin_panel/')
    context = {'form':form}
    return render(request, 'admin_panel/login.html', context)

def logout_user(request):
    logout(request)
    return redirect('/')
