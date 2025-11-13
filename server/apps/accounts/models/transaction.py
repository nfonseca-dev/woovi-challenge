from django.db import models, transaction
from .account import Account

class Transaction(models.Model):
    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )
    sender = models.ForeignKey(
        Account,
        on_delete=models.CASCADE,
        related_name="sent_transactions"
    )
    receiver = models.ForeignKey(
        Account,
        on_delete=models.CASCADE,
        related_name="received_transactions"
    )
    createdAt = models.DateField(auto_now=True)

    def __str__(self):
        return f"Transaction of {self.amount} from {self.sender.owner} to {self.receiver.owner}"

    def execute(self):
        if self.sender.balance < self.amount:
            raise ValueError("Insufficient funds")

        with transaction.atomic():
            self.sender.balance -= self.amount
            self.receiver.balance += self.amount
            self.sender.save(update_fields=["balance"])
            self.receiver.save(update_fields=["balance"])

            self.save()
