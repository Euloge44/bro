from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from client.models import Commande, CommandeStatus


@login_required
def dashboard(request):
    profile = getattr(request.user, 'livreur_profile', None)
    if not profile:
        return redirect('users:post_login_redirect')
    orders = Commande.objects.filter(livreur=profile)
    return render(request, 'livreur/dashboard.html', {'orders': orders})


@login_required
def available_orders(request):
    orders = Commande.objects.filter(livreur__isnull=True, statut__in=[CommandeStatus.PRETE, CommandeStatus.EN_LIVRAISON, CommandeStatus.EN_PREPARATION])
    return render(request, 'livreur/available_orders.html', {'orders': orders})


@login_required
def accept_order(request, commande_id: int):
    profile = request.user.livreur_profile
    commande = get_object_or_404(Commande, id=commande_id, livreur__isnull=True)
    commande.livreur = profile
    commande.statut = CommandeStatus.EN_LIVRAISON
    commande.save()
    messages.success(request, 'Commande acceptée !')
    return redirect('livreur:dashboard')


@login_required
def confirm_delivery(request, commande_id: int):
    profile = request.user.livreur_profile
    commande = get_object_or_404(Commande, id=commande_id, livreur=profile)
    commande.statut = CommandeStatus.LIVREE
    commande.save()
    messages.success(request, 'Commande livrée !')
    return redirect('livreur:dashboard')
