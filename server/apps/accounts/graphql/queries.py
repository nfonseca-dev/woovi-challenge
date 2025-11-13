from graphene import relay
from ..models import Account, Transaction
from .connections import AccountConnection, TransactionConnection

from graphql_jwt.decorators import login_required


class AccountQuery:
    accounts = relay.ConnectionField(AccountConnection)

    @login_required
    def resolve_accounts(root, info, **kwargs):
        return Account.objects.all()


class TransactionQuery:
    transactions = relay.ConnectionField(TransactionConnection)

    @login_required
    def resolve_transactions(root, info, **kwargs):
        return Transaction.objects.all()
