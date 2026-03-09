"""
Dashboard layout for the 4.2" ePaper display (400x300).

Weather-station screen with sensor readings, line graphs,
and decorative icon samples.
"""

from ssd1683 import BLACK, WHITE, EPD_WIDTH, EPD_HEIGHT
from icons import thermo, drop, sun, cloud, bolt, star, heart
from widgets import (
    center_x,
    center_x_in,
    center_x_scaled,
    big_text,
    gauge_bar,
    line_graph,
)

# ── Layout constants ─────────────────────────────────────────────────
_CW = 8
_HALF_W = EPD_WIDTH // 2

# ── Simulated sensor data ────────────────────────────────────────────
TEMP_VAL = 25.4
HUMID_VAL = 68

TEMP_24H = [
    22, 23, 22, 21, 20, 19, 18, 18,
    19, 21, 23, 25, 27, 28, 28, 27,
    26, 25, 24, 23, 22, 22, 21, 21,
]
HUMID_24H = [
    65, 68, 70, 72, 75, 78, 80, 82,
    80, 75, 70, 65, 60, 55, 52, 50,
    52, 55, 58, 62, 65, 68, 70, 72,
]


# ── Section renderers ────────────────────────────────────────────────


def _header(epd):
    """Black header bar with project title (y=0-29)."""
    epd.fill_rect(0, 0, EPD_WIDTH, 30, BLACK)
    h1 = "ESTACION METEOROLOGICA - SENTO S.A.S"
    h2 = "DESARROLLADO POR: JOSE PAVAS"
    epd.text(h1, center_x(h1), 4, WHITE)
    epd.text(h2, center_x(h2), 18, WHITE)


def _temp_panel(epd):
    """Temperature reading — left panel (x=0-199, y=32-82)."""
    text_x = 28
    text_w = _HALF_W - text_x - 4

    thermo(epd, 8, 42)

    lbl = "TEMPERATURA"
    epd.text(lbl, center_x_in(lbl, text_x, text_w), 34, BLACK)

    val = str(TEMP_VAL) + " C"
    vx = center_x_scaled(val, text_x, text_w, 2)
    big_text(epd, str(TEMP_VAL), vx, 50, BLACK, 2)

    deg_x = vx + len(str(TEMP_VAL)) * _CW * 2 + 2
    epd.rect(deg_x, 50, 4, 4, BLACK)
    epd.text("C", deg_x + 7, 54, BLACK)

    gw = text_w - 10
    gauge_bar(epd, text_x + 5, 72, gw, 8, int(TEMP_VAL * 2))


def _humid_panel(epd):
    """Humidity reading — right panel (x=200-399, y=32-82)."""
    text_x = _HALF_W + 28
    text_w = _HALF_W - 28 - 4

    drop(epd, _HALF_W + 6, 42)

    lbl = "HUMEDAD"
    epd.text(lbl, center_x_in(lbl, text_x, text_w), 34, BLACK)

    val = str(HUMID_VAL) + " %"
    vx = center_x_scaled(val, text_x, text_w, 2)
    big_text(epd, str(HUMID_VAL), vx, 50, BLACK, 2)

    pct_x = vx + len(str(HUMID_VAL)) * _CW * 2 + 4
    epd.text("%", pct_x, 54, BLACK)

    gw = _HALF_W - 28 - 4 - 10
    gauge_bar(epd, text_x + 5, 72, gw, 8, HUMID_VAL)


def _graph_section(epd):
    """Temperature & humidity graphs side by side (y=88-178)."""
    line_graph(epd, 55, 102, 135, 68, TEMP_24H, "Temp. (24h)")
    line_graph(epd, 255, 102, 135, 68, HUMID_24H, "Humedad (24h)")
    epd.vline(_HALF_W, 84, 98, BLACK)


def _symbols_row(epd):
    """Decorative icon samples (y=184-250)."""
    stitle = "Iconos / Simbolos"
    epd.text(stitle, center_x(stitle), 188, BLACK)

    symbols = [
        (star, 22, "Estrella"),
        (heart, 18, "Favorito"),
        (sun, 24, "Soleado"),
        (cloud, 28, "Nublado"),
        (bolt, 16, "Tormenta"),
    ]
    slot_w = EPD_WIDTH // len(symbols)
    for i, (fn, iw, label) in enumerate(symbols):
        cx = slot_w // 2 + i * slot_w
        fn(epd, cx - iw // 2, 206)
        epd.text(label, cx - len(label) * _CW // 2, 234, BLACK)


def _footer(epd):
    """Black footer bar with hardware info (y=278-299)."""
    epd.fill_rect(0, EPD_HEIGHT - 22, EPD_WIDTH, 22, BLACK)
    ft = "XIAO ESP32-S3 Plus | MicroPython"
    epd.text(ft, center_x(ft), EPD_HEIGHT - 16, WHITE)


# ── Main entry point ─────────────────────────────────────────────────


def demo_dashboard(epd):
    """Render the full dashboard with a single full refresh."""
    print("[6/6] Dashboard...")
    epd.fill(WHITE)

    _header(epd)
    _temp_panel(epd)
    _humid_panel(epd)

    # Dividers between sensor panels
    epd.vline(_HALF_W, 30, 54, BLACK)
    epd.hline(0, 84, EPD_WIDTH, BLACK)

    _graph_section(epd)
    epd.hline(0, 182, EPD_WIDTH, BLACK)

    _symbols_row(epd)
    _footer(epd)

    epd.rect(0, 0, EPD_WIDTH, EPD_HEIGHT, BLACK)
    epd.show_full()
    print("[6/6] Dashboard OK")
