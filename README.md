# ePaper Display — Seeed Studio XIAO ESP32-S3

> Proyecto MicroPython para una pantalla ePaper monocromatica de 4.2" (400x300, SSD1683)
> con XIAO ESP32-S3 Plus en la placa EE02.

---

## Hardware

| Componente  | Especificacion                                     |
| ----------- | -------------------------------------------------- |
| Display     | 4.2" ePaper monocromatico, 400 x 300 px, SSD1683  |
| Controlador | XIAO ESP32-S3 Plus (placa EE02)                    |
| CPU         | Dual-core LX7 @ 240 MHz                            |
| RAM         | 8 MB PSRAM (Octal)                                 |
| Flash       | 16 MB                                              |
| SPI         | CLK=7, MOSI=9, CS=44, DC=10, BUSY=4, RST=38       |
| Botones     | KEY0 = GPIO2, KEY1 = GPIO3, KEY2 = GPIO5           |
| Conector    | FPC 24 pines (jumper en posicion "24 Pin")          |

---

## Estructura del proyecto

```
ePaper-seeed-studio/
├── app/                       # Aplicacion MicroPython (se sube al dispositivo)
│   ├── boot.py                # Inicializacion del sistema
│   ├── main.py                # Punto de entrada — flujo demo de 6 pantallas
│   └── lib/
│       ├── ssd1683.py         # Driver ePaper (hereda framebuf.FrameBuffer)
│       ├── pins.py            # Definicion de pines GPIO
│       ├── demo_dashboard.py  # Layout del dashboard meteorologico
│       ├── widgets.py         # Componentes UI reutilizables
│       ├── icons.py           # Iconos pixel-art
│       └── image.py           # Bitmap de imagen (MONO_HLSB)
├── firmware/                  # Binarios .bin (van en GitHub Releases)
├── docs/                      # Referencia de hardware
├── images/                    # Imagenes fuente para conversion
└── tools/                     # Utilidades de desarrollo (PC)
```

---

## Inicio rapido

### 1. Flashear MicroPython

Ver [`firmware/README.md`](firmware/README.md) para el proceso completo.

```powershell
python -m esptool --chip esp32s3 --port COM3 erase_flash
python -m esptool --chip esp32s3 --port COM3 --baud 460800 write_flash -z 0x0 firmware/ESP32_GENERIC_S3-SPIRAM_OCT-20251209-v1.27.0.bin
```

### 2. Subir la aplicacion

**Con mpremote:**

```powershell
python -m mpremote connect COM3 cp -r app/lib/ :lib/ + cp app/main.py :main.py + cp app/boot.py :boot.py
```

**Con Pymakr (VS Code):** abrir el proyecto y hacer "Upload project". La carpeta `app/` es la raiz de sincronizacion.

### 3. Agregar imagenes personalizadas

1. Convertir la imagen a 400x300 monocromo en [image2cpp](https://javl.github.io/image2cpp/)
   — Canvas: `400x300` | Output: `plain bytes`
2. Pegar los bytes en `IMG_DATA = bytearray([...])` en `app/lib/image.py`
3. Previsualizar en PC: `python tools/preview_image.py`

---

## Flujo demo

| #   | Pantalla  | Descripcion                        | Refresh |
| --- | --------- | ---------------------------------- | ------- |
| 1   | Negro     | Relleno negro completo             | Full    |
| 2   | Blanco    | Relleno blanco completo            | Full    |
| 3   | Ajedrez   | Patron de ajedrez 20 px            | Full    |
| 4   | Info      | Informacion del proyecto           | Full    |
| 5   | Foto      | Imagen bitmap personalizada        | Full    |
| 6   | Dashboard | Estacion meteorologica con graficos | Full    |

---

## Referencias

| Recurso | Enlace |
| ------- | ------ |
| SSD1683 Datasheet          | [PDF](https://files.seeedstudio.com/wiki/Other_Display/42-epaper/IC%20Driver%20SSD1683%20Datasheet.PDF) |
| Seeed Studio 4.2" ePaper   | [Producto](https://www.seeedstudio.com/4-2-Monochrome-ePaper-Display-with-400x300-Pixels-p-5784.html) |
| XIAO ESP32-S3 Plus EE02    | [Producto](https://www.seeedstudio.com/XIAO-ePaper-Display-Board-ESP32-S3-EE02-p-6639.html) |
| CrowPanel MicroPython (MIT) | [GitHub](https://github.com/omiq/crowpanel) |

---

**Jose Pavas** — SENTO S.A.S
