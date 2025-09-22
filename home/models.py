from django.db import models
from django.contrib.auth.models import User
from datetime import datetime
from django.core.validators import MaxValueValidator



# class Customer(models.Model):
#     name = models.CharField(max_length=200)
    
class Market(models.Model):
    name = models.CharField(max_length=200)
    type = models.CharField(max_length=200)
    description =  models.CharField(max_length=10000)
    date_created = models.DateTimeField(default=datetime.now,blank=True)
    owner = models.ForeignKey(User,on_delete=models.CASCADE,related_name='markets_owned')
    def __str__(self):
        return self.name

    @property
    def market_orders_method(self):
        return Orders.objects.filter(market = self)
    @property
    def done_orders(self):
        return self.market_orders_method.filter(status__in=['shipped','paid'])
    
class Products(models.Model):
    market = models.ForeignKey(Market,on_delete=models.CASCADE,related_name='products')
    name = models.CharField(max_length=500)
    description = models.CharField(max_length=10000,null=True)
    price = models.DecimalField(decimal_places=2,max_digits=10)
    date_added = models.DateTimeField(default=datetime.now,blank=True)
    image = models.ImageField(blank=True,null=True)
    quantity = models.PositiveBigIntegerField(validators=[MaxValueValidator(99999)])
    def __str__(self):
        return self.name
    
class Orders(models.Model):
    STATUS_CHOICES= [('pending','Pending'),('paid','Paid'),('shipped','Shipped'),('canceled','Canceled')]
    customer_name = models.CharField(max_length=200)
    market = models.ForeignKey(Market,on_delete=models.CASCADE,related_name='market_orders')
    product = models.ForeignKey(Products,on_delete=models.CASCADE,related_name='product_orders')
    date_ordered = models.DateTimeField(default=datetime.now,blank=True)
    status = models.CharField(max_length=100,choices=STATUS_CHOICES,default="erorr")
    def __str__(self):
        return str(self.id)   
class Market_Visitors(models.Model):
    market = models.ForeignKey(Market,on_delete=models.CASCADE,related_name='Visitors')
    ip_visitor = models.GenericIPAddressField()
    date_of_visit = models.DateTimeField(default=datetime.now,blank=True)
    

    
# Create your models here.
