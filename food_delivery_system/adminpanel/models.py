from django.db import models

# Create your models here.


class PaymentConfig(models.Model):
    tmoney_enabled = models.BooleanField(default=False)
    flooz_enabled = models.BooleanField(default=False)
    paypal_enabled = models.BooleanField(default=False)
    card_enabled = models.BooleanField(default=False)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"PaymentConfig(tmoney={self.tmoney_enabled}, flooz={self.flooz_enabled})"
