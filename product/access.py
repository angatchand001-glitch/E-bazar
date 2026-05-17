from django.shortcuts import redirect
from django.contrib import messages 

def vendor_only(view_function):
    def wrapper_function(request, *args,**kwargs):
        if request.user.is_authenticated and request.user.is_staff:
            return view_function(request, *args, **kwargs)
        else:
            messages.error(request, 'you are not allowed to this page')
            return redirect('home')
    return wrapper_function
