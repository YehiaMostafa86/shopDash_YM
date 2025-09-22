from django.contrib import admin
from .models import Market,Products,Orders,Market_Visitors

admin.site.register(Market)
admin.site.register(Products)
admin.site.register(Orders)
admin.site.register(Market_Visitors)

# Register your models here.
