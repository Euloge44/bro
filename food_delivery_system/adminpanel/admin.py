from django.contrib import admin
from .models import PaymentConfig


@admin.register(PaymentConfig)
class PaymentConfigAdmin(admin.ModelAdmin):
    list_display = ('tmoney_enabled', 'flooz_enabled', 'paypal_enabled', 'card_enabled', 'updated_at')
