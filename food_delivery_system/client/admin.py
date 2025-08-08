from django.contrib import admin
from .models import ClientProfile, Commande


@admin.register(ClientProfile)
class ClientProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'adresse_livraison', 'telephone')


@admin.register(Commande)
class CommandeAdmin(admin.ModelAdmin):
    list_display = ('id', 'client', 'restaurant', 'plat', 'quantite', 'prix_total', 'statut', 'date_commande', 'livreur')
    list_filter = ('statut', 'restaurant', 'livreur')
