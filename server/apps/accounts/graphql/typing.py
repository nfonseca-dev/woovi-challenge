from asgiref.sync import sync_to_async
from graphene import relay
from graphene_django import DjangoObjectType

from ..models import Account, Transaction


class AccountType(DjangoObjectType):
    class Meta:
        model = Account
        interfaces = (relay.Node,)
        fields = "__all__"

    async def resolve_owner(parent, info):
        return await sync_to_async(lambda: parent.owner)()

    async def resolve_balance(parent, info):
        return await sync_to_async(lambda: parent.balance)()


class TransactionType(DjangoObjectType):
    class Meta:
        model = Transaction
        interfaces = (relay.Node,)
        fields = "__all__"
    
    async def resolve_amount(parent, info):
        return await sync_to_async(lambda: parent.amount)()

    async def resolve_sender(parent, info):
        return await sync_to_async(lambda: parent.sender)()

    async def resolve_receiver(parent, info):
        return await sync_to_async(lambda: parent.receiver)()
