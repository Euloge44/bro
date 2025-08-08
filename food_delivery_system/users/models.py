from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.apps import apps


class UserRole(models.TextChoices):
    CLIENT = 'client', _('Client')
    RESTAURANT = 'restaurant', _('Restaurant')
    LIVREUR = 'livreur', _('Livreur')
    ADMIN = 'admin', _('Admin')


class CustomUser(AbstractUser):
    role = models.CharField(max_length=20, choices=UserRole.choices, default=UserRole.CLIENT)
    photo_profil = models.ImageField(upload_to='profiles/', blank=True, null=True)
    coordonnees = models.TextField(blank=True, null=True)

    def __str__(self) -> str:
        return f"{self.username} ({self.role})"


class Notification(models.Model):
    utilisateur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    message = models.TextField()
    lu = models.BooleanField(default=False)
    date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self) -> str:
        return f"Notif #{self.id} to {self.utilisateur}: {self.message[:30]}..."


@receiver(post_save, sender=CustomUser)
def create_role_profile(sender, instance: "CustomUser", created, **kwargs):
    if kwargs.get('raw'):
        return
    if not created:
        return
    try:
        if instance.role == UserRole.CLIENT:
            ClientProfile = apps.get_model('client', 'ClientProfile')
            ClientProfile.objects.get_or_create(user=instance)
        elif instance.role == UserRole.RESTAURANT:
            RestaurantProfile = apps.get_model('restaurant', 'RestaurantProfile')
            RestaurantProfile.objects.get_or_create(user=instance, defaults={
                'nom_restaurant': f"Restaurant {instance.username}",
                'adresse': '',
                'description': '',
            })
        elif instance.role == UserRole.LIVREUR:
            LivreurProfile = apps.get_model('livreur', 'LivreurProfile')
            LivreurProfile.objects.get_or_create(user=instance)
    except Exception:
        pass
