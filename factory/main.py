
import time
import logging
import comunication

from Procesos import init
from Procesos import coccion
from Procesos import enfriado
from Procesos import lavado
from Procesos import macerado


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

    #init.iniciar()
    comunication.comprobar_conexion()

    logger.info("Sistema inicializado correctamente.")


# DETENER SISTEMA

def detener_sistema():
    global sistema_activo
    sistema_activo = False


# BUCLE PRINCIPAL

def main():
    global sistema_activo

    try:
        iniciar_sistema()

        logger.info("Sistema funcionando.")

        while sistema_activo:
            # Aquí recibiremos posteriormente
            # las órdenes de Node.js.

            time.sleep(1)

    except KeyboardInterrupt:
        logger.info("Parada solicitada desde consola.")

    except Exception:
        logger.exception("Error en el sistema.")

    finally:
        detener_sistema()

        logger.info("Cerrando Automatic-system...")

        # Aquí añadiremos la parada segura
        # de sensores y actuadores.

        logger.info("Sistema detenido.")


if __name__ == "__main__":
    main()
