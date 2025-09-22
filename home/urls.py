from django.urls import path
from . import views
urlpatterns = [
    path('profile/<str:owner>',views.profile,name='profile'),
    path('market',views.market,name='market'),
    path('<slug:marketName>/dashboard',views.dashboard,name='dashboard'),
    path('add_product',views.add_product,name='add_product'),
    path('<slug:marketName>/marketProfile',views.market_profile,name='market_profile'),
    path('<slug:marketName>/marketOrders',views.orders_page,name='orders_page'),
    path('<slug:marketName>/marketProducts',views.products_page,name='products_page'),
    
    
]