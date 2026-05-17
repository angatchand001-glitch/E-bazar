from django.contrib import admin
from django.urls import path, include
from .views import *

urlpatterns = [
    path('', index, name="home"),
    path('products', products, name="products"),
    path('productview/<int:product_id>/',productView, name= "productview" ),
    path('addtocart/<int:product_id>/', addtocart, name= "addtocart"),
    path('carts/', carts, name = "carts"),
    path('delete-cart/<int:cart_id>/', deleteCart,  name = 'delete-cart'),
    path('orderform/<int:Cart_id>/<int:product_id>', orderform, name = 'orderform'),
    path('myorder/', myorder, name="myorder"),
    path('stripe-form/', stripeForm, name='stripe-form'),
    path('create-checkout-session/<int:order_id>/<int:cart_id/', create_checkout_session, name ="create-checkout-session"),

]