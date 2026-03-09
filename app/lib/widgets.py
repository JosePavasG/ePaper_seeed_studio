"""
Reusable UI widgets for the ePaper display.

Provides text helpers, progress bars, and chart components
that can be used across different screen layouts.
"""

import framebuf
from ssd1683 import BLACK, WHITE, EPD_WIDTH

_CW = 8  # built-in font char width


# ── Text centering ───────────────────────────────────────────────────


def center_x(text):
    """X to center text across full display width."""
    return (EPD_WIDTH - len(text) * _CW) // 2


def center_x_in(text, x0, w):
    """X to center text within a region [x0, x0+w)."""
    return x0 + (w - len(text) * _CW) // 2


def center_x_scaled(text, x0, w, scale=2):
    """X to center scaled text within a region [x0, x0+w)."""
    return x0 + (w - len(text) * _CW * scale) // 2


# ── Text rendering ───────────────────────────────────────────────────


def big_text(fb, s, x, y, color=BLACK, scale=2):
    """Render text at Nx scale by pixel-doubling the 8x8 font."""
    w = len(s) * 8
    bpr = (w + 7) // 8
    tmp = bytearray(bpr * 8)
    tfb = framebuf.FrameBuffer(tmp, w, 8, framebuf.MONO_HLSB)
    tfb.fill(WHITE)
    tfb.text(s, 0, 0, BLACK)
    for row in range(8):
        for col in range(w):
            if tfb.pixel(col, row) == BLACK:
                fb.fill_rect(
                    x + col * scale, y + row * scale, scale, scale, color
                )


# ── Progress bar ─────────────────────────────────────────────────────


def gauge_bar(fb, x, y, w, h, pct):
    """Horizontal progress bar, 0-100%."""
    fb.rect(x, y, w, h, BLACK)
    fill_w = int((w - 2) * max(0, min(pct, 100)) / 100)
    if fill_w > 0:
        fb.fill_rect(x + 1, y + 1, fill_w, h - 2, BLACK)


# ── Charts ───────────────────────────────────────────────────────────


def line_graph(fb, gx, gy, w, h, data, title=""):
    """Line graph with axes, gridlines, and dot markers."""
    fb.hline(gx, gy + h, w, BLACK)
    fb.vline(gx, gy, h + 1, BLACK)

    if title:
        tx = gx + (w - len(title) * _CW) // 2
        fb.text(title, tx, gy - 12, BLACK)

    if not data:
        return

    lo, hi = min(data), max(data)
    rng = hi - lo or 1
    fb.text(str(int(hi)), gx - 26, gy, BLACK)
    fb.text(str(int(lo)), gx - 26, gy + h - 8, BLACK)

    # Dashed gridlines
    for gi in range(1, 4):
        yy = gy + gi * h // 4
        for xx in range(gx + 4, gx + w, 8):
            fb.hline(xx, yy, 3, BLACK)

    # Data points and lines
    n = len(data)
    px0, py0 = 0, 0
    for i, v in enumerate(data):
        px = gx + 1 + i * (w - 2) // max(n - 1, 1)
        py = gy + h - 1 - int((v - lo) / rng * (h - 2))
        if i > 0:
            fb.line(px0, py0, px, py, BLACK)
        fb.fill_rect(px - 1, py - 1, 3, 3, BLACK)
        px0, py0 = px, py
