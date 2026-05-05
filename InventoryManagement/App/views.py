from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Supplier, StockTransaction
from .forms import ProductForm, SupplierForm, UserRegistrationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Q, F
from django.core.paginator import Paginator

# Create your views here.
def home(request):
    return render(request, 'home.html')

@login_required
def display_products(request):
    products = Product.objects.all()
    paginator = Paginator(products, per_page=8)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    low_stock_product = Product.objects.filter(
        stockquantity__lte = F('stock_level')
    )
     
    return render(request, 'displayproducts.html', {'page_obj':page_obj, 'low_stock_product':low_stock_product})

@login_required
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Product added successfully.")
            return redirect("displayproducts")
    else:
        form = ProductForm()
    return render(request, 'addproduct.html', {'form': form})

@login_required
def update_product(request, id):
    product = get_object_or_404(Product, pk=id)
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance= product)
        if form.is_valid():
            form.save()
            messages.success(request, "Product updated successfully.")
            return redirect("displayproducts")
    else:
        form = ProductForm(instance=product)
    return render(request, 'updateproduct.html', {'form':form})

@login_required
def delete_product(request, id):
    product = get_object_or_404(Product, pk=id)
    if request.method == "POST":
        product.delete()
        messages.success(request, "Product deleted successfully.")
        return redirect("displayproducts")
        
    return render(request, 'deleteproduct.html', {'product':product})

@login_required
def display_suppliers(request):
    suppliers = Supplier.objects.all()
    paginator = Paginator(suppliers, per_page=5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'displaysuppliers.html', {'page_obj': page_obj})

@login_required
def add_supplier(request):
    if request.method == "POST":
        form = SupplierForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Supplier added successfully.")
            return redirect("displaysuppliers")
        
    else:
        form = SupplierForm()
    return render(request, 'addsupplier.html', {'form':form})

@login_required
def update_supplier(request, id):
    supplier = get_object_or_404(Supplier, pk=id)
    if request.method == "POST":
        form = SupplierForm(request.POST, instance=supplier)
        if form.is_valid():
            form.save()
            messages.success(request, "Supplier updated successfully.")
            return redirect("displaysuppliers")
    else:
        form = SupplierForm(instance=supplier)
    return render(request, 'updatesupplier.html', {'form':form})

@login_required
def delete_supplier(request, id):
    supplier = get_object_or_404(Supplier, pk=id)
    if request.method == "POST":
        supplier.delete()
        messages.success(request, "Supplier deleted successfully.")
        return redirect("displaysuppliers")
    return render(request, 'deletesupplier.html', {'supplier':supplier})

def Registration(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
            
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'form':form})

def Stock_In(request, id):
    product = get_object_or_404(Product, pk=id)
    
    if request.method == "POST":
        qty = int(request.POST['quantity'])
        
        product.stockquantity += qty
        product.save()
        
        StockTransaction.objects.create(
            product=product,
            transaction_type=StockTransaction.STOCK_IN,
            quantity=qty,
            note= "Purchase from supplier",
        )
        messages.success(request, "Stock added successfully.")
        return redirect("displayproducts")
    return render(request, 'addstock.html', {'product': product})
    
def Stock_Out(request, id):
    product = get_object_or_404(Product, pk=id)
    
    if request.method == "POST":
        qty = int(request.POST['quantity'])
        
        if product.stockquantity >= qty:
            product.stockquantity -= qty
            product.save()
        
            StockTransaction.objects.create(
                product=product,
                transaction_type=StockTransaction.STOCK_OUT,
                quantity=qty,
                note="Sale to customer", 
            )
            messages.success(request, "Stock reduced successfully.")
            return redirect("displayproducts")
        
        else:
            messages.error(request, "Entered quantity is greater than stock quantity.")
            return redirect("displayproducts")
    return render(request, 'reducestock.html', {'product': product})

def search_product(request):
    query = request.GET.get("search")
    
    if query:
        products = Product.objects.filter(
            Q(name__icontains=query) | Q(brand__icontains=query)
        )
        paginator = Paginator(products, per_page=8)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
    else:
        products = Product.objects.all()
        paginator = Paginator(products, per_page=8)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
    return render(request, 'searchproduct.html', {'page_obj':page_obj})

def search_supplier(request):
    query = request.GET.get("search")
    
    if query:
        suppliers = Supplier.objects.filter(
            Q(name__icontains=query) | Q(address__icontains=query)
        )
    else:
        suppliers = Supplier.objects.all()
    return render(request, 'searchsupplier.html', {'suppliers':suppliers})