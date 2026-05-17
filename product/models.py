from django.db import models

# Create your models here.

class Category(models.Model):
    title = models.CharField(max_length= 59, unique=True)
    created_at = models.DateTimeField(auto_now_add= True)

    def __str__(self):
        return self.title




class Product(models.Model):
    category =models.ForeignKey(Category, on_delete= models.CASCADE)
    # If a Category is deleted, then all Products linked to that category will also be deleted automatically.
    title = models.CharField(max_length=60)
    selling_price =  models.DecimalField(max_digits=10, decimal_places=2)
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    trending = models.BooleanField(default=False)
    tag = models.CharField(max_length=10)
    image = models.ImageField(upload_to='static/uploads')
    over_view = models.TextField()
    created_at = models.DateTimeField(auto_now_add= True)


    def __str__(self):
        return self.title


