
import time
import logging

# Importación de módulos de comunicación y procesos
import comunication

from Procesos import init
from Procesos import coccion
from Procesos import enfriado
from Procesos import lavado
from Procesos import macerado


# --------------------------------------------------
# CONFIGURACIÓN
# --------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

# --------------------------------------------------
# INICIALIZACIÓN DEL SISTEMA
# --------------------------------------------------

def iniciar_sistema():
    """Inicializa sensores, actuadores y comunicación."""

    logger.info("Iniciando Automatic-system...")

    try:
        init.iniciar()
        logger.info("Sensores y actuadores inicializados.")

        comunication.iniciar()
        logger.info("Comunicación con el servidor iniciada.")

    except Exception as error:
        logger.exception("Error durante la inicialización: %s", error)
        raise

# --------------------------------------------------
# BUCLE PRINCIPAL
# --------------------------------------------------

def main():
    """Función principal del programa."""

    try:
        iniciar_sistema()

        logger.info("Automatic-system funcionando correctamente.")

        while True:
            # Aquí añadiremos posteriormente la gestión
            # de los procesos y la recepción de órdenes.

            time.sleep(1)

    except KeyboardInterrupt:
        logger.info("Parada solicitada por el usuario.")

    except Exception:
        logger.exception("Error crítico en el sistema.")

    finally:
        logger.info("Cerrando Automatic-system...")

        # Aquí añadiremos posteriormente la desconexión
        # de sensores, actuadores y comunicación.

        logger.info("Sistema detenido.")

# --------------------------------------------------
# PUNTO DE ENTRADA
# --------------------------------------------------

if __name__ == "__main__":
    main()

