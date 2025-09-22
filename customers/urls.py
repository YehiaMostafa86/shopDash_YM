from django.urls import path
from . import views
urlpatterns = [
path('<slug:marketName>/shop',views.shop,name='shop'),

    
    
]