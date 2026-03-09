"""
Pixel-art icons for the ePaper display.

Each function draws an icon at position (x, y) using framebuf primitives.
All icons are monochrome (BLACK on WHITE background).
"""

from ssd1683 import BLACK, WHITE


# ── Weather icons ────────────────────────────────────────────────────


def thermo(fb, x, y):
    """Thermometer icon ~14x28."""
    fb.rect(x + 4, y, 6, 20, BLACK)
    fb.fill_rect(x + 1, y + 18, 12, 10, BLACK)
    for cx, cy in [
        (x + 1, y + 18),
        (x + 12, y + 18),
        (x + 1, y + 27),
        (x + 12, y + 27),
    ]:
        fb.pixel(cx, cy, WHITE)
    fb.fill_rect(x + 6, y + 8, 2, 12, BLACK)
    for t in range(y + 3, y + 18, 4):
        fb.hline(x + 10, t, 3, BLACK)


def drop(fb, x, y):
    """Water drop icon ~16x19, outlined with water-level fill."""
    widths = [
        2, 4, 4, 6, 8, 10, 12, 14,
        16, 16, 16, 16,
        14, 14, 12, 10, 8, 6, 4,
    ]
    # Solid outline
    for i, w in enumerate(widths):
        fb.hline(x + 8 - w // 2, y + i, w, BLACK)
    # White interior (2px border)
    for i, w in enumerate(widths):
        iw = w - 4
        if iw > 0:
            fb.hline(x + 8 - iw // 2, y + i, iw, WHITE)
    # Water fill (bottom half)
    for i in range(10, len(widths)):
        iw = widths[i] - 4
        if iw > 0:
            fb.hline(x + 8 - iw // 2, y + i, iw, BLACK)
    # Shine highlight
    fb.fill_rect(x + 5, y + 5, 2, 4, WHITE)


def sun(fb, x, y):
    """Sun icon ~24x24, circular body with separated rays."""
    cx, cy = x + 12, y + 12
    # Filled circular body (octagonal ~10px)
    fb.fill_rect(cx - 3, cy - 5, 7, 11, BLACK)
    fb.fill_rect(cx - 5, cy - 3, 11, 7, BLACK)
    fb.fill_rect(cx - 4, cy - 4, 9, 9, BLACK)
    # White center dot
    fb.fill_rect(cx - 1, cy - 1, 3, 3, WHITE)
    # Cardinal rays (2px wide, separated from body)
    fb.fill_rect(cx - 1, cy - 11, 2, 4, BLACK)
    fb.fill_rect(cx - 1, cy + 8, 2, 4, BLACK)
    fb.fill_rect(cx - 11, cy - 1, 4, 2, BLACK)
    fb.fill_rect(cx + 8, cy - 1, 4, 2, BLACK)
    # Diagonal rays (2px wide, separated from body)
    for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        for off in range(2):
            fb.line(
                cx + dx * 7 + off, cy + dy * 7,
                cx + dx * 10 + off, cy + dy * 10, BLACK,
            )


def cloud(fb, x, y):
    """Cloud icon ~28x16, puffy bumps with rounded base."""
    fb.fill_rect(x + 4, y + 5, 8, 5, BLACK)
    fb.hline(x + 5, y + 4, 6, BLACK)
    fb.hline(x + 6, y + 3, 4, BLACK)
    fb.fill_rect(x + 10, y + 2, 10, 8, BLACK)
    fb.hline(x + 11, y + 1, 8, BLACK)
    fb.hline(x + 12, y, 6, BLACK)
    fb.fill_rect(x + 19, y + 4, 6, 6, BLACK)
    fb.hline(x + 20, y + 3, 4, BLACK)
    fb.fill_rect(x + 1, y + 10, 26, 4, BLACK)
    fb.hline(x + 2, y + 14, 24, BLACK)
    fb.hline(x + 4, y + 15, 20, BLACK)


def bolt(fb, x, y):
    """Lightning bolt ~16x22, classic jagged shape."""
    fb.fill_rect(x + 5, y, 10, 2, BLACK)
    fb.fill_rect(x + 4, y + 2, 9, 2, BLACK)
    fb.fill_rect(x + 3, y + 4, 8, 2, BLACK)
    fb.fill_rect(x + 2, y + 6, 7, 2, BLACK)
    fb.fill_rect(x + 1, y + 8, 14, 3, BLACK)
    fb.fill_rect(x + 6, y + 11, 7, 2, BLACK)
    fb.fill_rect(x + 7, y + 13, 5, 2, BLACK)
    fb.fill_rect(x + 8, y + 15, 4, 2, BLACK)
    fb.fill_rect(x + 9, y + 17, 3, 2, BLACK)
    fb.fill_rect(x + 10, y + 19, 2, 2, BLACK)
    fb.pixel(x + 10, y + 21, BLACK)


# ── Decorative icons ─────────────────────────────────────────────────


def star(fb, x, y):
    """5-pointed star ~22x21, scanline filled."""
    # Each row: list of (x_offset, width) spans
    rows = [
        [(10, 3)],
        [(10, 3)],
        [(10, 3)],
        [(9, 5)],
        [(9, 5)],
        [(8, 7)],
        [(8, 7)],
        [(1, 21)],
        [(2, 19)],
        [(4, 15)],
        [(5, 13)],
        [(6, 11)],
        [(7, 9)],
        [(7, 9)],
        [(6, 11)],
        [(6, 11)],
        [(6, 5), (12, 5)],
        [(5, 5), (13, 5)],
        [(5, 3), (15, 3)],
        [(5, 2), (16, 2)],
        [(5, 1), (17, 1)],
    ]
    for i, spans in enumerate(rows):
        for ox, w in spans:
            fb.hline(x + ox, y + i, w, BLACK)


def heart(fb, x, y):
    """Filled heart icon ~18x14."""
    for lx, w in [(3, 5), (11, 5)]:
        fb.hline(x + lx, y, w, BLACK)
    for lx, w in [(2, 7), (10, 7)]:
        fb.hline(x + lx, y + 1, w, BLACK)
    for lx, w in [(1, 8), (9, 8)]:
        fb.hline(x + lx, y + 2, w, BLACK)
    widths = [18, 18, 18, 16, 14, 12, 10, 8, 6, 4, 2]
    for i, w in enumerate(widths):
        fb.hline(x + (18 - w) // 2, y + 3 + i, w, BLACK)
