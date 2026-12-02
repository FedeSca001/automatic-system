Proyecto: Automatic-system
El objetivo es automatizar la fabricación de cerveza utilizando una Raspberry Pi.

La arquitectura tendrá dos bloques principales:
1. Factory (Python): controla el proceso físico mediante sensores y actuadores.
2. Server (Node.js): gestiona la base de datos, recibe información de Python y muestra los datos en una interfaz HTML.

Estructura actual de carpetas
Automatic-system/
│
├── factory/
│   │
│   ├── main.py
│   │
│   ├── comunication.py
│   │
│   └── Procesos/
│       │
│       ├── init.py
│       ├── coccion.py
│       ├── enfriado.py
│       ├── lavado.py
│       └── macerado.py
│
└── server/
    └── DataBase/
        └── dataBase.js
    └── public/
        ├── index.html
        ├── index.css
        └── indexFront.js
    └──index.js


Función de cada archivo Python
Archivo	Responsabilidad
main.py	Punto de entrada principal del programa
comunication.py	Comunicación con el servidor Node.js
init.py	Inicialización y comprobación de sensores y actuadores
coccion.py	Automatización de la cocción
enfriado.py	Automatización del enfriamiento
lavado.py	Automatización del lavado
macerado.py	Automatización del macerado

entiendo que init.py será el encargado de comprobar que los componentes físicos funcionan antes de iniciar cualquier proceso.