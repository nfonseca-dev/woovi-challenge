import asyncio
import websockets


async def test_ws():
    uri = "ws://127.0.0.1:8000/ws/graphql"
    async with websockets.connect(uri, subprotocols=["graphql-ws"]) as websocket:

        print("Conectado ao servidor WebSocket em", uri)

        # Envia uma mensagem inicial (protocolo graphql-ws espera init)
        await websocket.send('{"type":"connection_init","payload":{}}')

        while True:
            msg = await websocket.recv()
            print("Mensagem recebida:", msg)

asyncio.run(test_ws())
