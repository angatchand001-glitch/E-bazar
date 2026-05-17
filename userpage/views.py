from django.shortcuts import render, redirect
from product.models import *
from django.contrib.auth.decorators import login_required
from.models import *
from django.contrib import messages
from .forms import *
from django .urls import reverse
# Create your views here.
def index(request):
    context ={
        'trending': Product.objects.filter(trending =True).order_by('-id') [:25]
    }
    return render(request, 'index.html', context)

def products(request):
    context = {
        'product' : Product.objects.all().order_by('-id')
    }
    return render(request, 'products.html', context)

def productView(request, product_id):
    product = Product.objects.get(id=product_id)
    context = {
        'item': product
    }
    return render(request, 'productview.html', context)
 

@login_required
def addtocart(request, product_id):
    product = Product.objects.get(id= product_id)
    user = request.user
    existingItem = Cart.objects.filter(product = product, user = user)
    if existingItem:
        messages.error(request, 'item already exist')
        return redirect ('productview', product_id)
    
    else:
        cart = Cart.objects.create(product=product ,  user = user)
        if cart:
            messages.success(request, 'item added to the cart')
            return redirect ('productview', product_id) 
        else:
            messages.error(request, 'something went wrong')
            return redirect('productview', product_id)
            

@login_required
def carts(request):
    user = request.user
    context = {
        'carts': Cart.objects.all().order_by('-id')
    }
    return render(request, 'carts.html', context)
@login_required
def deleteCart(request, cart_id):
    cart = Cart.objects.get(id = cart_id)
    cart.delete()
    messages.success(request, 'Cart Item Deleted')
    return redirect('carts')


@login_required
def orderform(request, Cart_id, product_id):
    user = request.user
    cart = Cart.objects.get(id= Cart_id)
    product = Product.objects.get(id= product_id)
    if request.method =='POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            quantity = request.POST.get('quantity')
            price = product.discounted_price
            total_price =int(quantity)* int(price)
            phone = request.POST.get('phone')
            email = request.POST.get('email')
            address = request.POST.get('address')
            payment_method = request.POST.get('payment_method')
            order = Order.objects.create(
                user = user,
                product = product,
                quantity = quantity,
                total_price = total_price,
                phone = phone,
                address = address,
                email = email,
                payment_method = payment_method,
                payment_status= False

                
            )
            if order.payment_method =='COD':
                cart = Cart.objects.get(id= Cart_id)
                cart.delete()
                messages.success(request, 'order placed successfully')
                return redirect('home')
            elif order.payment_method =='CARD':
                return redirect(reverse('stripe-form')+'?o_id ='+ str(order.id)+ '&c_id ='+str(cart.id))
            else:
                messages.error(request, 'Payment failed')
                return redirect('carts')
        
    context = {
        'orderform': OrderForm
    }
    return render (request, 'orderform.html', context)


def stripeForm(request):
    cart_id= request.GET.get('c_id')
    order_id= request.GET.get('o_id')
    cart = Cart.objects.get(id=cart_id)
    order = Order.objects.get(id=order_id)

    context = {
        'order':order,
        'cart': cart
    }
    return render(request,'checkout.html', context)


import stripe
def create_checkout_session(request, order_id, cart_id):
    pass







@login_required
def myorder(request):
    user = request.user
    context = {
        'orders':Order.objects.filter(user = user)
    }
    return render(request, 'myorder.html', context)







