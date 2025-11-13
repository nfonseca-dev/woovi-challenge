import graphene
import graphql_jwt
import channels_graphql_ws
import asyncio

from roles.graphql.mutations import CreateUserMutation
from roles.graphql import Users

from apps.accounts.graphql import AccountQuery, AccountMutation, TransactionQuery, TransactionMutation

from apps.accounts.graphql.subscription import TransactionNotificationSubscription


class ChatSubscription(channels_graphql_ws.Subscription):
    event = graphene.String()

    class Arguments:
        room = graphene.String()

    async def subscribe(self, info, room=None):
        return [room]

    async def publish(self, info, room=None):
        return ChatSubscription(event=self["event"])


class SendMessage(graphene.Mutation):
    ok = graphene.Boolean()

    class Arguments:
        room = graphene.String(required=True)
        text = graphene.String(required=True)

    def mutate(self, info, room, text):
        # dispara o evento em background
        asyncio.create_task(
            ChatSubscription.broadcast(
                group=room,
                payload={"event": text},
            )
        )
        return SendMessage(ok=True)


class Query(
    Users,
    AccountQuery,
    TransactionQuery,
    graphene.ObjectType
):
    pass


class Mutation(graphene.ObjectType):
    create_user_mutation = CreateUserMutation.Field()
    create_account = AccountMutation.Field()
    create_transaction = TransactionMutation.Field()
    token_auth = graphql_jwt.ObtainJSONWebToken.Field()
    verify_token = graphql_jwt.Verify.Field()
    refresh_token = graphql_jwt.Refresh.Field()
    revoke_token = graphql_jwt.Revoke.Field()
    send_message = SendMessage.Field()


class Subscription(graphene.ObjectType):
    chat_sub = ChatSubscription.Field()
    transaction_notification = TransactionNotificationSubscription.Field()


schema = graphene.Schema(query=Query, mutation=Mutation,
                         subscription=Subscription)
