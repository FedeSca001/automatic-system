
import asyncio
import websockets
import json
import logging

logger = logging.getLogger(__name__)

# Clientes conectados
clients = set()

# Función para gestionar órdenes
command_callback = None


def set_command_callback(callback):
    """Registra la función que procesará las órdenes recibidas."""
    global command_callback
    command_callback = callback


async def handler(websocket):
    """Gestiona cada conexión WebSocket."""
    clients.add(websocket)
    logger.info("Cliente HTML conectado")

    try:
        async for message in websocket:
            try:
                data = json.loads(message)
            except json.JSONDecodeError:
                logger.warning("Mensaje JSON inválido: %s", message)
                continue

            logger.info("Mensaje recibido: %s", data)

            # Procesar orden recibida
            if command_callback:
                await command_callback(data)

    except websockets.exceptions.ConnectionClosed:
        logger.info("Conexión cerrada")

    except Exception:
        logger.exception("Error gestionando cliente")

    finally:
        clients.discard(websocket)
        logger.info("Cliente HTML desconectado")


async def send_sensor_data(data):
    """Envía datos de sensores a todos los clientes."""
    if not clients:
        return

    message = json.dumps(data)

    results = await asyncio.gather(
        *(client.send(message) for client in clients),
        return_exceptions=True
    )

    for client, result in zip(list(clients), results):
        if isinstance(result, Exception):
            clients.discard(client)


async def start_websocket(host="0.0.0.0", port=8765):
    """Inicia el servidor WebSocket."""
    async with websockets.serve(handler, host, port):
        logger.info("WebSocket activo en puerto %s", port)
        await asyncio.Future()
