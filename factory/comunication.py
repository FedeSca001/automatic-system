
import requests

SERVER_URL = "http://localhost:3000"


def comprobar_conexion():
    try:
        response = requests.get(SERVER_URL)
        return response.status_code == 200
    except requests.RequestException:
        return False


def enviar_datos(datos):
    try:
        response = requests.post(
            f"{SERVER_URL}/api/data",
            json=datos
        )
        return response.json()
    except requests.RequestException as error:
        print("Error de comunicación:", error)
        return None
