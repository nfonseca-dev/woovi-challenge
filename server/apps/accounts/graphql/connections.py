from graphene import relay
from .typing import AccountType, TransactionType


class AccountConnection(relay.Connection):
    class Meta:
        node = AccountType


class TransactionConnection(relay.Connection):
    class Meta:
        node = TransactionType
