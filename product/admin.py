from django.contrib import admin
from .models import *

# Register your models here.

@admin.register(Category)
class AdminCategory(admin.ModelAdmin):
    list_display = ['title', 'created_at']

@admin.register(Product)
class AdminProduct(admin.ModelAdmin):
    list_display = ['title','trending', 'stock', 'created_at']
    list_filter = 'created_at',
    search_fields = 'title', 'overview', 'tag'
