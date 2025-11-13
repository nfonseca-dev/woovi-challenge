from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Transaction
from .graphql.subscription import TransactionNotificationSubscription
from graphql_relay import from_global_id, to_global_id


@receiver(post_save, sender=Transaction)
def broadcast_new_message(sender, instance, created, **kwargs):
    if created:
        print("Broadcasting new transaction:", instance.receiver)

        TransactionNotificationSubscription.broadcast_transaction(
            transaction=instance,
            user_id=str(to_global_id("UserType", instance.receiver.owner.id))
        )
