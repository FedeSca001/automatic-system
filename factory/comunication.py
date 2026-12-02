
import requests

SERVER_URL = "http://localhost:3000"
TIMEOUT = 5


def get(endpoint):
    try:
        response = requests.get(
            f"{SERVER_URL}/{endpoint}",
            timeout=TIMEOUT
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print("Error GET:", error)
        return None


def post(endpoint, datos):
    try:
        response = requests.post(
            f"{SERVER_URL}/{endpoint}",
            json=datos,
            timeout=TIMEOUT
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print("Error POST:", error)
        return None


def delete(endpoint):
    try:
        response = requests.delete(
            f"{SERVER_URL}/{endpoint}",
            timeout=TIMEOUT
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print("Error DELETE:", error)
        return None


def update(endpoint, datos):
    try:
        response = requests.put(
            f"{SERVER_URL}/{endpoint}",
            json=datos,
            timeout=TIMEOUT
        )
        response.raise_for_status()
        return response.json()

    except requests.RequestException as error:
        print("Error UPDATE:", error)
        return None


def comprobar_conexion():
    return get("api/status") is not None
