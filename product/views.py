from django.shortcuts import render, redirect
from .models import*
from .forms import *
from django.contrib import messages
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ProductForm
from .access import *
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required
@vendor_only
def dashboard(request):
    return render(request, 'vendor/dashboard.html')

@login_required
@vendor_only
def allCategories(request):
    context = {
        'categories': Category.objects.all()
    }
    return render(request, 'vendor/allcategories.html', context)

def addCategory(request):
    if request.method =="POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'category added ')
            return redirect('all-categories')
        
        else:
            messages.success(request, 'category not Added ')
            return render(request,'vendor/addcategory.html',{form: form})

    context = {
        'form': CategoryForm
    }
    return render(request,'vendor/addcategory.html', context )


def deleteCategory(request,  category_id):
    category = Category.objects.get(id= category_id)
    category.delete()
    messages.success(request, 'Category Deleted ')
    return redirect('all-categories')

def updateCategory(request, category_id):
    category = Category.objects.get(id= category_id)

    if request.method =="POST":
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'category updated')
            return redirect('all-categories')
        
        else:
            messages.success(request, 'category not updated ')
            return render(request,'vendor/updatecategory.html',{form: form})

    context = {
        'form': CategoryForm(instance=category)
    }
    return render(request,'vendor/updatecategory.html', context )

@login_required
@vendor_only
def allProducts(request):
    context = {
        'products':Product.objects.all()
    }
    return render(request, 'vendor/allproducts.html', context)


@login_required
@vendor_only
def addProduct(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()  # <-- FIXED
            messages.success(request, 'Product added successfully')
            return redirect('all-products')
        else:
            messages.error(request, 'Error! Product not added')
            return render(request, "vendor/addproduct.html", {'form': form})

    
    form = ProductForm()  
    return render(request, "vendor/addproduct.html", {'form': form})

@login_required
@vendor_only
def deleteProduct(request, product_id):
    product = Product.objects.get(id= product_id)
    product.delete()
    messages.success(request, 'product Deleted ')
    return redirect('all-products')

@login_required
@vendor_only
def updateProduct(request, product_id):
    product = Product.objects.get(id= product_id)

    if request.method =="POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'product updated')
            return redirect('all-products')
        
        else:
            messages.success(request, 'product not updated ')
            return render(request,'vendor/updateproduct.html',{form: form})

    context = {
        'form': ProductForm(instance=product)
    }
    return render(request,'vendor/updateproduct.html', context )
