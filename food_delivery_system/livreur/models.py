from django.db import models
from django.conf import settings


class LivreurProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='livreur_profile')
    moyen_transport = models.CharField(max_length=100, blank=True)
    disponible = models.BooleanField(default=True)

    def __str__(self) -> str:
        return f"Livreur({self.user.username})"
