from django import forms
from .models import Product, Supplier
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class ProductForm(forms.ModelForm):
    class Meta:
        model= Product
        fields = [
            'supplier',
            'image',
            'name',
            'brand',
            'purchase_price',
            'selling_price',
            'unit',
            'stockquantity',
        ]
        
class SupplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = '__all__'
        
class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField()
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')
        