// CONECTAR con el servidor WebSocket de Python
const socket = new WebSocket("ws://192.168.1.100:8765");
// Cuando se conecta
socket.onopen = () => {
    document.getElementById("estado").textContent = "Conectado";
    console.log("WebSocket conectado");
};
// RECIBIR datos desde Python y escribirlos en HTML
socket.onmessage = (event) => {
    const datos = JSON.parse(event.data);
    // Escribir temperatura
    if (datos.temperatura !== undefined)
        document.getElementById("temperatura").textContent = datos.temperatura;
    // Escribir humedad
    if (datos.humedad !== undefined)
        document.getElementById("humedad").textContent = datos.humedad;

    console.log("Datos recibidos:", datos);
};
// Cuando se desconecta
socket.onclose = () => {
    document.getElementById("estado").textContent = "Desconectado";
};
// Gestionar errores
socket.onerror = (error) => {
    console.error("Error WebSocket:", error);
};
// ENVIAR órdenes desde HTML a Python
function enviarOrden(orden) {
    if (socket.readyState === WebSocket.OPEN) {
        socket.send(JSON.stringify({ orden: orden }));
    } else {
        console.error("WebSocket no conectado");
    }
}
