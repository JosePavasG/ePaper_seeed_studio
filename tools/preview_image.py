"""
Preview ePaper image data as PNG.

Converts the hex bytearray from image.py into a viewable PNG file.
Usage: python tools/preview_image.py
"""

import re
from PIL import Image

WIDTH = 400
HEIGHT = 300
IMG_PY = "app/lib/image.py"
OUTPUT = "tools/preview.png"

data = open(IMG_PY, encoding="utf-8").read()
vals = re.findall(r"0x([0-9a-fA-F]{2})", data)
raw = bytes(int(v, 16) for v in vals)

expected = WIDTH * HEIGHT // 8
if len(raw) != expected:
    print(f"ERROR: {len(raw)} bytes, esperado {expected}")
    raise SystemExit(1)

img = Image.new("1", (WIDTH, HEIGHT))
pixels = img.load()
for y in range(HEIGHT):
    for x in range(WIDTH):
        byte_idx = y * (WIDTH // 8) + x // 8
        bit = 7 - (x % 8)
        pixels[x, y] = (raw[byte_idx] >> bit) & 1

img.save(OUTPUT)
print(f"Preview guardada en {OUTPUT}")
