# Firmware

> Binarios `.bin` para el ESP32-S3. No se versionan en git — se publican en **GitHub Releases**.

---

## Archivos

| Archivo | Descripcion |
| ------- | ----------- |
| `ESP32_GENERIC_S3-SPIRAM_OCT-20251209-v1.27.0.bin` | MicroPython generico descargado de [micropython.org](https://micropython.org/download/ESP32_GENERIC_S3/) |
| `XIAO_ESP32S3_Compilado.bin` | Firmware completo extraido del dispositivo (MicroPython + app) |

> **Nota:** El XIAO ESP32-S3 Plus usa PSRAM Octal (8 MB). Siempre descargar la variante **SPIRAM_OCT**.

---

## 1. Flash del firmware generico (dispositivo nuevo)

**Requisito:** `pip install esptool`

Poner en modo boot: mantener **BOOT** → presionar **RESET** → soltar **BOOT**.

```powershell
python -m esptool --chip esp32s3 --port COM3 erase_flash
python -m esptool --chip esp32s3 --port COM3 --baud 460800 write_flash -z 0x0 firmware/ESP32_GENERIC_S3-SPIRAM_OCT-20251209-v1.27.0.bin
```

Presionar **RESET** para reiniciar. Verificar con:

```powershell
python -m mpremote connect COM3
```

> Si aparece `>>>` el interprete esta listo. Salir con `Ctrl+]`.

---

## 2. Subir la aplicacion

```powershell
python -m mpremote connect COM3 cp -r app/lib/ :lib/ + cp app/main.py :main.py + cp app/boot.py :boot.py
python -m mpremote connect COM3 reset
```

---

## 3. Extraer firmware compilado (para replicar)

Con el dispositivo funcionando (MicroPython + app), se extrae el flash completo como un solo `.bin`:

```powershell
python -m esptool --chip esp32s3 --port COM8 read_flash 0 0x800000 firmware/XIAO_ESP32S3_Compilado.bin
```

> Copia los primeros 8 MB del flash (firmware + filesystem + app).

---

## 4. Flashear firmware compilado (replicar a otro dispositivo)

```powershell
python -m esptool --chip esp32s3 --port COM3 erase_flash
python -m esptool --chip esp32s3 --port COM3 --baud 460800 write_flash -z 0x0 firmware/XIAO_ESP32S3_Compilado.bin
```

---

## Referencia de comandos

| Comando                      | Descripcion                                   |
| ---------------------------- | --------------------------------------------- |
| `erase_flash`                | Borra toda la memoria flash                   |
| `write_flash -z 0x0 <file>` | Escribe un `.bin` desde la direccion 0         |
| `read_flash 0 0x800000 <file>` | Lee 8 MB del flash y los guarda como `.bin` |
| `--port COM3`                | Puerto serial (cambiar segun la PC)            |
| `--baud 460800`              | Velocidad de transferencia (quitar si falla)   |
