from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name= "home"),
    path('App/', views.home, name= "apphome"),
    path('displayproduct/', views.display_products, name= "displayproducts"),
    path('addproduct/', views.add_product, name= "addproduct"),
    path('editproduct/<int:id>/', views.update_product, name= "updateproduct"),
    path('deleteproduct/<int:id>', views.delete_product, name= "deleteproduct"),
    path('displaysupplier/', views.display_suppliers, name= "displaysuppliers"),
    path('addsupplier/', views.add_supplier, name= "addsupplier"),
    path('updatesupplier/<int:id>/', views.update_supplier, name= "updatesupplier"),
    path('deletesupplier/<int:id>/', views.delete_supplier, name= "deletesupplier"),
    path('register/', views.Registration, name= "register"),
    path('addstock/<int:id>/', views.Stock_In, name= "addstock"),
    path('reducestock/<int:id>/', views.Stock_Out, name= "reducestock"),
    path('searchproduct/', views.search_product, name="searchproduct"),
    path('searchsupplier/', views.search_supplier, name="searchsupplier"),
]
