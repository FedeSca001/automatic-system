
import time
import logging
import asyncio
import comunication

from Procesos import init
#from Procesos import coccion
#from Procesos import enfriado
#from Procesos import lavado
#from Procesos import macerado
import webSocketsFunctions as ws


# CONFIGURACIÓN

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

sistema_activo = True


# INICIALIZACIÓN

def iniciar_sistema():
    logger.info("Iniciando Automatic-system...")

    # init.iniciar()
    comunication.comprobar_conexion()

    logger.info("Sistema inicializado correctamente.")


# BUCLE PRINCIPAL

async def bucle_principal():
    global sistema_activo

    while sistema_activo:
        # Aquí irá el control de sensores y actuadores
        await asyncio.sleep(1)


# MAIN

async def main():
    global sistema_activo

    try:
        iniciar_sistema()

        logger.info("Sistema funcionando.")

        await asyncio.gather(
            ws.start_websocket(),
            bucle_principal()
        )

    except KeyboardInterrupt:
        logger.info("Parada solicitada desde consola.")

    except Exception:
        logger.exception("Error en el sistema.")

    finally:
        sistema_activo = False
        logger.info("Sistema detenido.")

if __name__ == "__main__":
    asyncio.run(main())
