from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect
from django.db.models import Sum, Count

from users.models import CustomUser, UserRole
from client.models import Commande, CommandeStatus
from restaurant.models import RestaurantProfile
from livreur.models import LivreurProfile


def is_adminpanel(user: CustomUser) -> bool:
    return user.is_staff or user.role == UserRole.ADMIN


@login_required
@user_passes_test(is_adminpanel)
def dashboard(request):
    total_orders = Commande.objects.count()
    revenue = Commande.objects.filter(statut=CommandeStatus.LIVREE).aggregate(total=Sum('prix_total'))['total'] or 0
    top_restaurants = RestaurantProfile.objects.annotate(revenue=Sum('commandes__prix_total')).order_by('-revenue')[:5]
    top_livreurs = LivreurProfile.objects.annotate(livrees=Count('livraisons')).order_by('-livrees')[:5]
    return render(request, 'adminpanel/dashboard.html', {
        'total_orders': total_orders,
        'revenue': revenue,
        'top_restaurants': top_restaurants,
        'top_livreurs': top_livreurs,
    })
