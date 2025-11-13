import graphene
from graphene import relay
from graphene_django import DjangoObjectType

from graphql_relay import from_global_id
from django.contrib.auth import get_user_model


class UserType(DjangoObjectType):
    class Meta:
        model = get_user_model()
        interfaces = (relay.Node,)
        fields = ("email", "date_of_birth")
    real_id = graphene.Int(source="pk")


class CreateUserMutation(relay.ClientIDMutation):
    class Input:
        email = graphene.String(required=True)
        password = graphene.String(required=True)
        date_of_birth = graphene.Date(required=True)

    user = graphene.Field(UserType)

    @classmethod
    def mutate_and_get_payload(cls, root, info, email, password, date_of_birth):
        User = get_user_model()

        user = User.objects.create_user(
            email=email,
            password=password,
            date_of_birth=date_of_birth
        )

        return CreateUserMutation(user=user)
