const express = require("express");
const path = require("path");
const app = express();
const PORT = process.env.PORT || 3000;

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});


/* EXPRESS */
app.use(express.json());
app.get("/", (req, res) => res.send("¡Hola mundo 🌍"));
app.use("/html/beer", express.static(path.join(__dirname, "Public")));
app.use((req, res) => res.status(404).json({ error: "Ruta no encontrada" }));

app.listen(PORT, "0.0.0.0", () => {
            console.log("Servidor en puerto:", PORT);

    });

