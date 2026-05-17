from django.urls import path
from .views import *
urlpatterns = [
    path('register/', UserRegister, name = "register"),
    path('login/', userLogin, name = "login"),
     path('logout/', userLogout, name = "logout"),

]
