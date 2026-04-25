from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')

def nonvegstarters(request):
    return render(request,'nonvegstarters.html')    

def veg(request):
    return render(request,'vegstarters.html')

def tiffin(request):
    return render(request,'tiffins.html')

def drinks(request):
    return render(request,'drinks.html')

def icecream(request):
    return render(request,'icecreams.html')

def cakes(request):
    return render(request,'cakes.html')

def biryanis(request):
    return render(request,'biryanis.html')
