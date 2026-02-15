from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Bike, Cart

def home(request):
    bikes = Bike.objects.all()[:4]
    return render(request, 'home.html', {'bikes': bikes})


@login_required
def add_to_cart(request, bike_id):
    bike = Bike.objects.get(id=bike_id)
    Cart.objects.create(user=request.user, bike=bike)
    return redirect('cart')


@login_required
def cart(request):
    items = Cart.objects.filter(user=request.user)
    return render(request, 'cart.html', {'items': items})


def user_login(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('home')
    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('home')


@login_required
def profile(request):
    return render(request, 'profile.html')
