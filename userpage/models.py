from django.db import models
from django.core.validators import MinLengthValidator
from django.contrib.auth.models import User
from product.models import *

# Create your models here.
class SiteInfo(models.Model):
    favicon = models.ImageField(upload_to='static/uploads')
    logo = models.ImageField(upload_to='static/uploads')
    name = models.CharField(max_length=60)
    email = models.EmailField()
    address = models.CharField(max_length=200)
    bio = models.TextField()
    phone = models.CharField(max_length=20, validators=[MinLengthValidator(10)])
    fb_link = models.URLField(blank=True, null=True)
    instagram_link = models.URLField(blank=True, null=True)


    def __str__(self):
        return self.name
    

class Cart(models.Model):
    user =models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)


    def __str__(self):
        return f"{self.user.username} - {self.product.title}"
    



class Order(models.Model):
    PAYMENTS = [
    ('COD', 'Cash on Delivery'),
    ('CARD', 'Card Payment'),
]
    user =models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    total_price = models.DecimalField(max_digits=14, decimal_places=2)
    email = models.EmailField()
    address = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, validators=[MinLengthValidator(10)])
    payment_method =models.CharField(max_length=50, choices=PAYMENTS)
    payment_status= models.BooleanField(default = False, null = True)
    order_status = models.CharField(max_length=100, default='pending')
    created_at= models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.product.title}"