from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Commande
from .utils import notify_user


@receiver(post_save, sender=Commande)
def notify_order_created(sender, instance: Commande, created, **kwargs):
    if not created:
        return
    # Notify restaurant owner
    owner = instance.restaurant.user
    notify_user(owner.id, {
        'title': 'Nouvelle commande',
        'message': f'Commande #{instance.id} reçue: {instance.plat.nom} x{instance.quantite}',
    })
    # Notify client confirmation
    notify_user(instance.client.user.id, {
        'title': 'Commande passée',
        'message': f'Votre commande #{instance.id} a été créée.',
    })