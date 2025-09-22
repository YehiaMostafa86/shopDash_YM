from django.shortcuts import render, redirect, get_object_or_404
from home.models import Market


def shop(request,marketName):
    market = get_object_or_404(Market,name=marketName)
    
    
    return render(request,'shop/shop.html')

# Create your views here.
