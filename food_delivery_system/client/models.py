from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _


class ClientProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='client_profile')
    adresse_livraison = models.CharField(max_length=255, blank=True)
    telephone = models.CharField(max_length=50, blank=True)

    def __str__(self) -> str:
        return f"ClientProfile({self.user.username})"


class CommandeStatus(models.TextChoices):
    EN_ATTENTE = 'en_attente', _('En attente')
    EN_PREPARATION = 'en_preparation', _('En préparation')
    PRETE = 'prete', _('Prête')
    EN_LIVRAISON = 'en_livraison', _('En livraison')
    LIVREE = 'livree', _('Livrée')


class Commande(models.Model):
    client = models.ForeignKey('client.ClientProfile', on_delete=models.CASCADE, related_name='commandes')
    restaurant = models.ForeignKey('restaurant.RestaurantProfile', on_delete=models.CASCADE, related_name='commandes')
    plat = models.ForeignKey('restaurant.Plat', on_delete=models.CASCADE, related_name='commandes')
    quantite = models.PositiveIntegerField(default=1)
    personnalisation = models.TextField(blank=True, null=True)
    prix_total = models.DecimalField(max_digits=10, decimal_places=2)
    statut = models.CharField(max_length=20, choices=CommandeStatus.choices, default=CommandeStatus.EN_ATTENTE)
    date_commande = models.DateTimeField(auto_now_add=True)
    livreur = models.ForeignKey('livreur.LivreurProfile', on_delete=models.SET_NULL, null=True, blank=True, related_name='livraisons')

    class Meta:
        ordering = ['-date_commande']

    def __str__(self) -> str:
        return f"Commande #{self.id} - {self.plat.nom} x{self.quantite} ({self.statut})"
