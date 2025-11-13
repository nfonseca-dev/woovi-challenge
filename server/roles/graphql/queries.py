import graphene
from graphql_jwt.decorators import login_required
from graphene_django import DjangoObjectType
from django.contrib.auth import get_user_model


class UserType(DjangoObjectType):
    class Meta:
        model = get_user_model()
        fields = ("id", "email")


class Users(graphene.ObjectType):
    users = graphene.List(UserType)

    @login_required
    def resolve_users(self, info, **kwargs):
        User = get_user_model()
        return User.objects.all()
