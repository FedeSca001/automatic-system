import asyncio
import websockets
import json

clients = set()  # Clientes HTML conectados

# RECIBIR mensajes desde JavaScript
async def handler(websocket):
    clients.add(websocket)
    print("Cliente conectado")
    try:
        async for message in websocket:
            data = json.loads(message)  # Convertir JSON a Python
            print("Orden recibida:", data)
    finally:
        clients.discard(websocket)
        print("Cliente desconectado")

# ENVIAR datos desde Python a JavaScript
async def send_sensor_data(data):
    message = json.dumps(data)  # Convertir Python a JSON
    for client in clients:
        await client.send(message)  # Enviar por WebSocket

# INICIAR servidor WebSocket
async def start_websocket():
    async with websockets.serve(handler, "0.0.0.0", 8765):
        print("Servidor WebSocket iniciado")
        await asyncio.Future()  # Mantener servidor activo