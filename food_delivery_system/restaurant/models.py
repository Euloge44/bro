from django.db import models
from django.conf import settings


class RestaurantProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='restaurant_profile')
    nom_restaurant = models.CharField(max_length=150)
    banniere = models.ImageField(upload_to='restaurants/bannieres/', blank=True, null=True)
    adresse = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)

    def __str__(self) -> str:
        return self.nom_restaurant


class Plat(models.Model):
    restaurant = models.ForeignKey(RestaurantProfile, on_delete=models.CASCADE, related_name='plats')
    nom = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='plats/', blank=True, null=True)
    disponible = models.BooleanField(default=True)

    def __str__(self) -> str:
        return f"{self.nom} - {self.restaurant.nom_restaurant}"
