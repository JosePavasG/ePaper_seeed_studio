"""
ePaper 4.2" Demo — flujo de 6 pantallas.

  1. Negro completo
  2. Blanco completo
  3. Ajedrez
  4. Info del proyecto (centrada)
  5. Imagen (Photo)
  6. Dashboard (se queda estatico)
"""

import framebuf
from time import sleep_ms
from ssd1683 import EPD42, BLACK, WHITE, EPD_WIDTH, EPD_HEIGHT
from widgets import center_x
from demo_dashboard import demo_dashboard
from image import IMG_DATA

PAUSE = 3000


def main():
    epd = EPD42()

    # ── 1. Negro ────────────────────────────────────────────────
    print("[1/6] Negro...")
    epd.fill(BLACK)
    epd.show_full()
    sleep_ms(PAUSE)

    # ── 2. Blanco ───────────────────────────────────────────────
    print("[2/6] Blanco...")
    epd.fill(WHITE)
    epd.show_full()
    sleep_ms(PAUSE)

    # ── 3. Ajedrez ──────────────────────────────────────────────
    print("[3/6] Ajedrez...")
    epd.fill(WHITE)
    tile = 20
    for y in range(0, EPD_HEIGHT, tile):
        for x in range(0, EPD_WIDTH, tile):
            if (x // tile + y // tile) % 2 == 0:
                epd.fill_rect(x, y, tile, tile, BLACK)
    epd.show_full()
    sleep_ms(PAUSE)

    # ── 4. Info del proyecto ────────────────────────────────────
    print("[4/6] Info...")
    epd.fill(WHITE)
    lines = [
        'ePaper 4.2" - SSD1683',
        "400 x 300 px",
        "XIAO ESP32-S3 Plus",
        "MicroPython",
        "",
        "SENTO S.A.S",
        "Jose Pavas",
    ]
    spacing = 18
    total_h = len(lines) * spacing
    start_y = (EPD_HEIGHT - total_h) // 2
    for i, line in enumerate(lines):
        if line:
            epd.text(line, center_x(line), start_y + i * spacing, BLACK)
    epd.rect(2, 2, EPD_WIDTH - 4, EPD_HEIGHT - 4, BLACK)
    epd.show_full()
    sleep_ms(PAUSE)

    # ── 5. Imagen (Photo) ──────────────────────────────────────
    print("[5/6] Photo...")
    if len(IMG_DATA) == EPD_WIDTH * EPD_HEIGHT // 8:
        fb = framebuf.FrameBuffer(IMG_DATA, EPD_WIDTH, EPD_HEIGHT, framebuf.MONO_HLSB)
        epd.blit(fb, 0, 0)
        epd.show_full()
    else:
        print("  Sin imagen, saltando...")
    sleep_ms(PAUSE)

    # ── 6. Dashboard (se queda estatico) ────────────────────────
    demo_dashboard(epd)
    epd.sleep()


main()
