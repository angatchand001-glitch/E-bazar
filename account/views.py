from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from .forms import *
from django.contrib.auth import authenticate, login, logout

# Create your views here.


def UserRegister(request):
    if request.method =="POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'user created successfully')
            return redirect('login')
        else:
            messages.error(request,'invalid user')
            return render(request, 'auth/register.html', {'form': form})
    context = {
        'form': UserCreationForm
    }
    return render(request, 'auth/register.html', context)


def userLogin(request):
    if request.method =="POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            data = request.POST
            user = authenticate(request, username = data['username'], password = data['password'])
            if user is not None:

                login(request, user)
                if user.is_superuser:
                    return redirect('/admin')
                elif user.is_staff:

                    messages.success(request,f'welcome,{user.username},\n are logged in' )
                    return redirect('all-products')
                elif user.is_active:
                    messages.success(request,f'welcome,{user.username},\n are logged in' )
                    return redirect('home')
            else:
                messages.error(request,'invalid user')
                return redirect(request, 'auth/login.html', {'loginform':form})
    context = {
        'loginform': LoginForm()
    }
    return render(request, 'auth/login.html', context)


def userLogout(request):
    logout(request)
    messages.success(request , 'User logged out!')
    return redirect('login')