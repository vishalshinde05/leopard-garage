from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Bike, Category, Cart

admin.site.register(Bike)
admin.site.register(Category)
admin.site.register(Cart)
