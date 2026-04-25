from django.urls import path
from . import views

urlpatterns = [
    path('', views.home,name='home'),
    path('nonvegstarters/', views.nonvegstarters, name='nonvegstarters'),
    path('veg/',views.veg,name='veg'),
    path('tiffin/',views.tiffin,name='tiffin'),
    path('drinks/',views.drinks,name='drinks'),
    path('icecream/',views.icecream,name='icecream'),
    path('cakes/',views.cakes,name='cakes'),
    path('biryanis/',views.biryanis,name='biryanis'),



]
