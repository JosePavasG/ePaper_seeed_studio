# Imagenes

> Imagenes fuente para conversion a formato bitmap del ePaper (1-bit monocromo, 400x300).

---

## Conversion con image2cpp

Usar [image2cpp](https://javl.github.io/image2cpp/) con la siguiente configuracion:

| Parametro        | Valor         |
| ---------------- | ------------- |
| Canvas size      | `400 x 300`  |
| Background color | `White`       |
| Output format    | `plain bytes` |

Copiar el array hex generado y pegarlo en `app/lib/image.py` dentro de `IMG_DATA = bytearray([...])`.

---

## Notas

- Formato interno: **MONO_HLSB** (horizontal, LSB first)
- Para fotos usar **dithering Floyd-Steinberg** en el editor de imagen
- Previsualizar en PC: `python tools/preview_image.py`
