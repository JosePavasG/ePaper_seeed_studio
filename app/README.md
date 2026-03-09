# Aplicacion

> Codigo MicroPython que se sube al filesystem del ESP32-S3.

---

## Archivos principales

| Archivo   | Descripcion                                          |
| --------- | ---------------------------------------------------- |
| `boot.py` | Se ejecuta primero al encender (inicializacion)      |
| `main.py` | Punto de entrada — ejecuta el flujo demo de 6 pantallas |

---

## Librerias (`lib/`)

| Modulo              | Descripcion                                                    |
| ------------------- | -------------------------------------------------------------- |
| `ssd1683.py`        | Driver ePaper. Hereda `framebuf.FrameBuffer`. Refresh: full, fast, partial |
| `pins.py`           | Pines GPIO para SPI, botones y bateria                         |
| `demo_dashboard.py` | Layout del dashboard meteorologico con graficos e iconos       |
| `widgets.py`        | Componentes UI: texto centrado/escalado, barras gauge, graficos |
| `icons.py`          | Iconos pixel-art: termometro, gota, sol, nube, rayo, estrella, corazon |
| `image.py`          | Bitmap de foto en formato MONO_HLSB (400x300 = 15,000 bytes)  |

---

## Filesystem del dispositivo

MicroPython agrega `/lib/` a `sys.path` automaticamente.

```
/
├── boot.py
├── main.py
└── lib/
    ├── ssd1683.py
    ├── pins.py
    ├── demo_dashboard.py
    ├── widgets.py
    ├── icons.py
    └── image.py
```
