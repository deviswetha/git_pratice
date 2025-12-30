from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def cafe(request):
    return render(request, 'Inventory.html')

def indexpage(request):
    return render(request,'index.html')


def ordermanagement(request):
    return render(request, 'ordermanagement.html')


def billing(request):
    return render(request, 'billing.html')

def index(request):
    context = {
        "coffee": [
            {"name": "Espresso", "price": 120, "desc": "Strong and bold espresso coffee.", "image": "img/coffee-1.jpg"},
            {"name": "Cappuccino", "price": 150, "desc": "Espresso with steamed milk foam.", "image": "img/coffee-2.jpg"},
        ],
        "tea": [
            {"name": "Masala Tea", "price": 40, "desc": "Traditional Indian masala tea.", "image": "img/tea-1.jpg"},
        ],
        "snacks": [
            {"name": "Veg Sandwich", "price": 80, "desc": "Fresh veggie sandwich.", "image": "img/snack-1.jpg"},
        ],
        "desserts": [
            {"name": "Chocolate Cake", "price": 90, "desc": "Rich chocolate cake slice.", "image": "img/dessert-1.jpg"},
        ]
    }
    return render(request, "index.html", context)

def loginpage(request):
    return render(request, "login.html")    