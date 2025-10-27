# System imports ----------------------------------------------------------------------------------------------------

from django.shortcuts import render, redirect, HttpResponseRedirect
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required

# Models imports ----------------------------------------------------------------------------------------------------

from categories.models import *
from products.models import *
from sliders.models import *
from carts.models import *
from profiles.models import *

# Forms imports ----------------------------------------------------------------------------------------------------

from main.forms import *
from carts.forms import *
from profiles.forms import *
from message.forms import *

# Main ----------------------------------------------------------------------------------------------------

def index(request):

    slider = Slider.objects.all()
    collection = Collection.objects.all()
    product = Product.objects.all()

    context = {
        'slider':slider,
        'collection':collection,
        'product':product,
    }

    return render(request, 'main/index.html', context)

def shop(request, i):
    sub_parametr = None
    sort_parametr = 'name'

    category = Category.objects.get(id=i)
    subcategory = SubCategory.objects.filter(category=category)
    product = []

    for x in subcategory:
        pro = Product.objects.filter(subcategory=x)
        product += pro
    
    if "sub_sort" in request.GET:
        sub_parametr = request.GET.get("sub_sort")
        if sub_parametr != "All":
            sub = SubCategory.objects.get(name=sub_parametr)
            product = Product.objects.filter(subcategory=sub)
    
    page = request.GET.get('page', 1)

    paginator = Paginator(product, 4)
    try:
        product = paginator.page(page)
    except PageNotAnInteger:
        product = paginator.page(1)
    except EmptyPage:
        product = paginator.page(paginator.num_pages)

    context = {
        'subcategory':subcategory,
        'product':product,
        'sub_parametr':sub_parametr,
        'i':i,
    }

    return render(request, 'main/shop.html', context)

def product(request, i):

    product = Product.objects.get(id=i)
    other_products = product.related_products()

    context = {
        'product':product,
        'other_products':other_products,
    }

    return render(request, 'main/product.html', context)

def contact(request):

    form = MessageForm()

    context = {
        'form':form,
    }

    return render(request, 'main/contact.html', context)

def send_message(request):

    form = MessageForm(request.POST)
    if form.is_valid():
        form.save()
        return redirect('/')
    
    return render(reuqest, 'main/contact.html', {'form':form})

def search_product(request):
    search = request.POST.get('search')
    product = Product.objects.filter(name__contains=search)

    context = {
        'product':product,
        'search':search,
    }

    return render(request, 'main/shop.html', context)

# Cart ----------------------------------------------------------------------------------------------------

def cart(request):
    return render(request, 'main/cart.html')

def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    form = ProfileForm(instance=profile)

    context = {
        'form':form,
        'profile':profile,
    }

    return render(request, 'main/profile.html', context)

def update_profile(request, i):
    profile = Profile.objects.get(id=i)
    form = ProfileForm(request.POST, instance=profile)
    form.save()

    return redirect('/profile/')

def checkout(request):

    form = OrderForm()

    context = {
        'form':form,
    }

    return render(request, 'main/checkout.html', context)

@login_required(login_url='/login/')
def add_to_cart(request, i):
    product = Product.objects.get(id=i)
    cart, created = Cart.objects.get_or_create(user=request.user, is_ordered=False)
    cartitem, created = CartItem.objects.get_or_create(cart=cart, product=product)
    cartitem.quantity += int(request.POST.get('add_quantity', 1))
    cartitem.save()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER', '/'))

@login_required(login_url='/login/')
def remove_from_cart(request, i):
    product = Product.objects.get(id=i)
    cart, created = Cart.objects.get_or_create(user=request.user, is_ordered=False)
    cartitem, created = CartItem.objects.get_or_create(cart=cart, product=product)
    cartitem.quantity -= int(request.POST.get('add_quantity', 1))
    cartitem.save()

    if cartitem.quantity == 0:
        cartitem.delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER', '/'))

def clear_cart(request):
    cartitem = CartItem.objects.all()
    cartitem.delete()

    return HttpResponseRedirect(request.META.get('HTTP_REFERER', '/'))

def checkout_order(request):
    form = OrderForm(request.POST)
    if form.is_valid:
        cart, created = Cart.objects.get_or_create(user=request.user, is_ordered=False)

        order = form.save(commit=False)
        order.cart = cart
        order.save()

        cart.is_ordered = True
        cart.save()

        return redirect('/')
    
    context = {
        'form':form,
    }

    return render(request, 'main/checkout.html', context)

# Login ----------------------------------------------------------------------------------------------------

def login_u(request):
    form = LoginForm()

    context = {
        'form':form,
    }

    return render(request, 'main/login.html', context)

def register(request):
    form = RegisterForm()

    context = {
        'form':form,
    }
    
    return render(request, 'main/register.html', context)

def register_user(request):
    form = RegisterForm(request.POST)
    if form.is_valid():
        user = form.save()
        profile = Profile(user=user).save()
        login(request, user)
        return redirect('/')
    context = {'form':form}
    return render(request, 'main/register.html', context)

def login_user(request):
    form = LoginForm(request, request.POST)
    if form.is_valid():
        uname = request.POST.get('username')
        pas = request.POST.get('password')
        user = authenticate(username = uname, password = pas)
        if user is not None:
            login(request, user)
            return redirect('/')
    context = {'form':form}
    return render(request, 'main/login.html', context)

def logout_user(request):
    logout(request)
    return redirect('/')