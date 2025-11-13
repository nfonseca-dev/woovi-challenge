"""
ASGI config for core project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

import os
from channels.auth import AuthMiddlewareStack
from channels_graphql_ws import GraphqlWsConsumer

from .schema import schema

from channels.routing import ProtocolTypeRouter, URLRouter
from django.core.asgi import get_asgi_application
from django.urls import path

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

django_asgi_app = get_asgi_application()


class MyGraphqlWsConsumer(GraphqlWsConsumer):
    schema = schema
    async def on_connect(self, payload):
        print("Cliente conectado ao WebSocket")


application = ProtocolTypeRouter({
    "http": django_asgi_app,
    "websocket": AuthMiddlewareStack(
        URLRouter([
            path("ws/graphql", MyGraphqlWsConsumer.as_asgi()),
        ])
    ),
})