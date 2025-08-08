from django.contrib import admin
from .models import LivreurProfile


@admin.register(LivreurProfile)
class LivreurProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'moyen_transport', 'disponible')
    list_filter = ('disponible',)
