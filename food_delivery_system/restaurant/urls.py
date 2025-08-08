from django.urls import path
from . import views

app_name = 'restaurant'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('menu/', views.menu_manage, name='menu_manage'),
    path('orders/', views.orders_live, name='orders_live'),
]