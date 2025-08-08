from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Sum

from .models import RestaurantProfile, Plat
from client.models import Commande, CommandeStatus


@login_required
def dashboard(request):
    profile = getattr(request.user, 'restaurant_profile', None)
    if not profile:
        return redirect('users:post_login_redirect')
    revenue = Commande.objects.filter(restaurant=profile, statut=CommandeStatus.LIVREE).aggregate(total=Sum('prix_total'))['total'] or 0
    orders = Commande.objects.filter(restaurant=profile)[:10]
    return render(request, 'restaurant/dashboard.html', {'orders': orders, 'revenue': revenue})


@login_required
def menu_manage(request):
    profile = request.user.restaurant_profile
    plats = profile.plats.all()
    return render(request, 'restaurant/menu_manage.html', {'plats': plats})


@login_required
def orders_live(request):
    profile = request.user.restaurant_profile
    orders = Commande.objects.filter(restaurant=profile)
    return render(request, 'restaurant/orders_live.html', {'orders': orders})
