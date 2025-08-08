from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Sum

from .models import ClientProfile, Commande, CommandeStatus
from restaurant.models import RestaurantProfile, Plat


@login_required
def dashboard(request):
    client_profile = getattr(request.user, 'client_profile', None)
    orders = Commande.objects.filter(client=client_profile)[:10]
    total_spent = orders.aggregate(total=Sum('prix_total'))['total'] or 0
    return render(request, 'client/dashboard.html', {
        'orders': orders,
        'total_spent': total_spent,
    })


@login_required
def list_restaurants(request):
    restaurants = RestaurantProfile.objects.all()
    return render(request, 'client/restaurants.html', {'restaurants': restaurants})


@login_required
def restaurant_menu(request, restaurant_id: int):
    restaurant = get_object_or_404(RestaurantProfile, id=restaurant_id)
    plats = restaurant.plats.filter(disponible=True)
    return render(request, 'client/menu.html', {'restaurant': restaurant, 'plats': plats})


@login_required
def create_order(request, plat_id: int):
    plat = get_object_or_404(Plat, id=plat_id, disponible=True)
    client_profile = request.user.client_profile
    if request.method == 'POST':
        quantite = int(request.POST.get('quantite', 1))
        personnalisation = request.POST.get('personnalisation', '')
        prix_total = plat.prix * quantite
        Commande.objects.create(
            client=client_profile,
            restaurant=plat.restaurant,
            plat=plat,
            quantite=quantite,
            personnalisation=personnalisation,
            prix_total=prix_total,
        )
        messages.success(request, 'Commande créée avec succès !')
        return redirect('client:order_history')
    return render(request, 'client/create_order.html', {'plat': plat})


@login_required
def order_history(request):
    orders = Commande.objects.filter(client=request.user.client_profile)
    return render(request, 'client/orders.html', {'orders': orders})
