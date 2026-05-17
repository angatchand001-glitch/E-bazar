from django.urls import path
from .views import *

urlpatterns = [
    path('dashboard/', dashboard,  name = "dashboard"),
    path('all-categories/', allCategories, name= "all-categories"),
    path('add-category/', addCategory , name= "add-category"),
    path('delete-category/<int:category_id>/',deleteCategory, name = "delete-category" ),
    path('update-category/<int:category_id>/',updateCategory, name = "update-category" ),

    # for products
    
    
   path('all-products/', allProducts, name = "all-products"),
   path('add-product/', addProduct, name = "add-product"),
   path('delete-product/<int:product_id>/',deleteProduct, name = "delete-product" ),
   path('update-product/<int:product_id>/',updateProduct, name = "update-product" ),
]
