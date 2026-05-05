from django.db import models

# Create your models here.
class Supplier(models.Model):
    name = models.CharField(max_length=200)
    contact_number = models.CharField(max_length=13)
    address = models.CharField(max_length=200)
    supply_product = models.CharField(max_length=200)
    
    def __str__(self):
        return self.name
    
class Product(models.Model):
    unit_type = [
        ('kgs', 'KGs'),
        ('Pkt', 'Packets'),
        ('Btl', 'Bottle'),
        ('Pcs', 'Piece'),
    ]
    
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name="products", null= True, blank= True)
    image = models.ImageField(upload_to='images/')
    name = models.CharField(max_length=200)
    brand = models.CharField(max_length=200)
    purchase_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    selling_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    unit = models.CharField(max_length=3, choices= unit_type)
    stockquantity = models.IntegerField(default=0)
    stock_level = models.IntegerField(default=5)
    expiry = models.DateField(auto_now=True)
    
    def __str__(self):
        return self.name
    
class StockTransaction(models.Model):
    STOCK_IN = "In"
    STOCK_OUT = "Out"
    
    transaction = [
        (STOCK_IN, 'Stock_In'),
        (STOCK_OUT, 'Stock_Out'),
    ]
    
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    transaction_type = models.CharField(max_length=3, choices=transaction)
    quantity = models.PositiveIntegerField()
    date = models.DateTimeField(auto_now_add=True)
    note = models.CharField(max_length=250, blank=True)
    
    def __str__(self):
        return f"{self.product} - {self.transaction_type} - {self.quantity}."