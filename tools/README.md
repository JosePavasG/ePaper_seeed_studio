# Herramientas de Desarrollo

> Utilidades que se ejecutan en la PC, no en el ESP32.

---

## preview_image.py

Convierte los datos bitmap de `app/lib/image.py` a un PNG para previsualizar la imagen antes de subirla al dispositivo.

**Requisito:** `pip install Pillow`

```powershell
python tools/preview_image.py
```

Genera `tools/preview.png`.
