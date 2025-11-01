from django.shortcuts import render
from .models import Food
# Create your views here.

def index(request):
    foods = Food.objects.all()
    return render(request, 'core/index.html', {'foods': foods})

def salads(request):
    salads = Food.objects.filter(category__contains = 'salads')
    return render(request, 'core/salads.html', {'salads':salads})

def maindishes(request):
    maindishes = Food.objects.filter(category__contains = 'maindishes')
    return render(request, 'core/maindishes.html', {'maindishes':maindishes})

def desserts(request):
    desserts = Food.objects.filter(category__contains = 'desserts')
    return render(request, 'core/desserts.html', {'desserts':desserts})

def beverages(request):
    beverages = Food.objects.filter(category__contains = 'beverages')
    return render(request, 'core/beverages.html', {'beverages':beverages})

def sorted(request):
    foods = Food.objects.order_by('price')
    return render(request, 'core/sorted.html', {'foods': foods})