from django.contrib import admin
from .models import RestaurantProfile, Plat


@admin.register(RestaurantProfile)
class RestaurantProfileAdmin(admin.ModelAdmin):
    list_display = ('nom_restaurant', 'user', 'adresse')


@admin.register(Plat)
class PlatAdmin(admin.ModelAdmin):
    list_display = ('nom', 'restaurant', 'prix', 'disponible')
    list_filter = ('disponible', 'restaurant')
