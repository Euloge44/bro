from django.urls import path
from . import views

app_name = 'livreur'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('available/', views.available_orders, name='available_orders'),
    path('accept/<int:commande_id>/', views.accept_order, name='accept_order'),
    path('confirm/<int:commande_id>/', views.confirm_delivery, name='confirm_delivery'),
]