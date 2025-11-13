import graphene
from graphene import relay
from graphql_relay import from_global_id

from django.contrib.auth import get_user_model
from graphql_relay import from_global_id
from decimal import Decimal

from ..models import Account, Transaction
from .typing import AccountType, TransactionType


class AccountMutation(relay.ClientIDMutation):
    class Input:
        owner_id = graphene.ID(required=True)
        balance = graphene.Decimal(required=False)

    account = graphene.Field(AccountType)

    @classmethod
    def mutate_and_get_payload(cls, root, info, owner_id, balance):
        print(owner_id)
        UserModel = get_user_model()
        owner = UserModel.objects.get(pk=owner_id)

        account = Account.objects.create(
            owner=owner,
            balance=balance or Decimal("0.00")
        )

        return AccountMutation(account=account)


class TransactionMutation(graphene.Mutation):
    ok = graphene.Boolean()
    transaction = graphene.Field(TransactionType)

    class Arguments:
        amount = graphene.Decimal(required=True)
        sender_id = graphene.ID(required=True)
        receiver_id = graphene.ID(required=True)

    def mutate(self, info, amount, sender_id, receiver_id):
        sender_pk = from_global_id(sender_id)[1]
        receiver_pk = from_global_id(receiver_id)[1]

        sender = Account.objects.get(pk=sender_pk)
        receiver = Account.objects.get(pk=receiver_pk)

        transaction = Transaction(
            amount=Decimal(amount),
            sender=sender,
            receiver=receiver
        )

        transaction.execute()
        transaction.save()
        sender.save()
        receiver.save()

        return TransactionMutation(ok=True, transaction=transaction)
