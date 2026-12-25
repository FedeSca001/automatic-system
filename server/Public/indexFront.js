
const socket = new WebSocket("ws://192.168.1.100:8765");

// Sustituye la IP por la IP real de tu Raspberry Pi.

socket.onopen = () => {
    document.getElementById("estado").textContent = "Conectado";
    console.log("WebSocket conectado");
};

socket.onmessage = (event) => {
    const datos = JSON.parse(event.data);
    console.log("Datos recibidos:", datos);
    if (datos.temperatura !== undefined) {
        document.getElementById("temperatura").textContent =
            datos.temperatura;
    }

    if (datos.humedad !== undefined) {
        document.getElementById("humedad").textContent =
            datos.humedad;
    }
};

socket.onclose = () => {
    document.getElementById("estado").textContent = "Desconectado";
};

socket.onerror = (error) => {
    console.error("Error WebSocket:", error);
};

function enviarOrden(orden) {
    if (socket.readyState === WebSocket.OPEN) {
        socket.send(JSON.stringify({ orden: orden }));
    } else {
        console.error("WebSocket no conectado");
    }
}
