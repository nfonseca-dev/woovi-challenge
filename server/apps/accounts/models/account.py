from django.db import models
from django.conf import settings
from decimal import Decimal


class Account(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    balance = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00")
    )
    createdAt = models.DateField(auto_now=True)

    def __str__(self):
        return f"Owner {self.owner} | Balance {self.balance}"
