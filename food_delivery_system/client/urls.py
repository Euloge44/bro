from django.urls import path
from . import views

app_name = 'client'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('restaurants/', views.list_restaurants, name='list_restaurants'),
    path('restaurant/<int:restaurant_id>/', views.restaurant_menu, name='restaurant_menu'),
    path('order/<int:plat_id>/', views.create_order, name='create_order'),
    path('orders/', views.order_history, name='order_history'),
]