import time
import csv
from datetime import datetime
import board
import adafruit_dht

# ---------------------------------------------------------------------
# CONFIGURACIÓN DEL SENSOR Y ARCHIVO
# ---------------------------------------------------------------------
# Inicializamos el DHT22 indicando que el pin de datos está en GPIO 4 (Pin físico 7)
dhtDevice = adafruit_dht.DHT22(board.D4)

# Nombre del archivo CSV donde guardaremos la serie temporal
NOMBRE_ARCHIVO = "datos_temperatura.csv"

# ---------------------------------------------------------------------
# PREPARACIÓN DEL ARCHIVO CSV
# ---------------------------------------------------------------------
# Abrimos el archivo en modo 'append' (añadir) para no sobrescribir datos previos
with open(NOMBRE_ARCHIVO, mode='a', newline='') as file:
    # Si el archivo es nuevo (tamaño igual a 0), escribimos los encabezados
    if file.tell() == 0:
        writer = csv.writer(file)
        writer.writerow(["Fecha y Hora", "Temperatura (C)", "Humedad (%)"])

print("--- INICIANDO REGISTRO DE DATOS CON DHT22 / AM2302 ---")
print("Esperando 3 segundos para la estabilización del sensor...")
time.sleep(3)
print(f"Los datos se guardarán automáticamente en: {NOMBRE_ARCHIVO}")
print("Presiona Ctrl+C para detener la grabación.\n")

# ---------------------------------------------------------------------
# FUNCIÓN DE LECTURA CON REINTENTOS
# ---------------------------------------------------------------------
def leer_sensor_con_reintentos(max_intentos=5):
    """
    Los sensores DHT utilizan un protocolo de un solo hilo muy sensible al timing del SO.
    Esta función reintenta la lectura hasta obtener un dato válido sin bloquear el programa.
    """
    for intento in range(max_intentos):
        try:
            temp = dhtDevice.temperature
            hum = dhtDevice.humidity
            if temp is not None and hum is not None:
                return temp, hum
        except RuntimeError:
            # Los errores de sincronización puntuales son normales en sensores DHT
            time.sleep(1)
        except Exception as e:
            print(f"Error crítico en el sensor: {e}")
            break
    return None, None

# ---------------------------------------------------------------------
# BUCLE PRINCIPAL DE CAPTURA
# ---------------------------------------------------------------------
try:
    while True:
        # Marca de tiempo con formato ISO estándar (Año-Mes-Día Hora:Minuto:Segundo)
        ahora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        temp, hum = leer_sensor_con_reintentos()

        if temp is not None and hum is not None:
            # 1. Mostrar la lectura formateada en la consola
            print(f"[{ahora}] -> REGISTRADO: Temp = {temp:.1f} °C | Humedad = {hum:.1f} %")
            
            # 2. Guardar en el archivo CSV y forzar la escritura en la MicroSD
            with open(NOMBRE_ARCHIVO, mode='a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow([ahora, f"{temp:.1f}", f"{hum:.1f}"])
                file.flush() # flush() evita que los datos queden en la caché de RAM si se corta la luz
        else:
            print(f"[{ahora}] -> Reintentando lectura del sensor...")

        # El DHT22 requiere al menos 2 segundos entre mediciones (usamos 3 por seguridad)
        time.sleep(3)

except KeyboardInterrupt:
    print("\n--- REGISTRO DETENIDO CORRECTAMENTE POR EL USUARIO ---")
    dhtDevice.exit()