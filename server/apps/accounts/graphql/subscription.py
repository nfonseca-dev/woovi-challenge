import graphene
import channels_graphql_ws

from .typing import TransactionType


class TransactionNotificationSubscription(channels_graphql_ws.Subscription):
    transaction = graphene.Field(TransactionType)

    class Arguments:
        user_id = graphene.ID()

    def subscribe(self, info, user_id=None):
        return [user_id]

    def publish(self, info, user_id=None):
        return TransactionNotificationSubscription(transaction=self["transaction"])

    @classmethod
    def broadcast_transaction(cls, transaction, user_id):
        cls.broadcast(
            group=user_id,
            payload={"transaction": transaction}
        )
