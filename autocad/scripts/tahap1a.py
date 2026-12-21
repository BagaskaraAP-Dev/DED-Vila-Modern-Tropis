# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 1a: grid, dinding bata double-line, kusen (pintu, jendela, sliding)."""
from ded_lib import *

# Dinding as (exterior + partisi), dipakai juga di Tahap 2 dan 4
WALL_SEGS = [
    (0, 4000, 10000, 4000), (0, 4000, 0, 14000), (10000, 4000, 10000, 8000),
    (6500, 8000, 10000, 8000), (6500, 8000, 6500, 14000), (0, 14000, 6500, 14000),
    (0, 8000, 4200, 8000), (4200, 8000, 4200, 14000), (0, 11000, 4200, 11000),
    (5200, 9500, 6500, 9500), (5200, 9500, 5200, 11000),
    (4200, 11000, 6500, 11000), (4200, 12000, 6500, 12000),
]
B = 100  # rect bukaan menembus tebal dinding
OPENINGS = [
    (600, 4000 - B, 3000, 4000 + B),      # jendela dapur (balik kisi ulin)
    (4400, 4000 - B, 5600, 4000 + B),     # P1 pivot 1200
    (7000, 4000 - B, 9400, 4000 + B),     # J1 curtain glass
    (-B, 8900, B, 10100),                 # jendela KT2
    (-B, 12100, B, 13500),                # jendela master
    (10000 - B, 5000, 10000 + B, 7000),   # jendela samping living (J1)
    (6700, 8000 - B, 9700, 8000 + B),     # PG1 sliding 3 panel
    (6500 - B, 8150, 6500 + B, 9350),     # pintu kaca koridor -> deck
    (4200 - B, 8250, 4200 + B, 9150),     # P2 KT2
    (4300, 11000 - B, 5200, 11000 + B),   # P2 pintu suite
    (4200 - B, 11150, 4200 + B, 11900),   # bukaan walk-in -> master
    (5200 - B, 9950, 5200 + B, 10750),    # P3 KM2
    (5500, 12000 - B, 6300, 12000 + B),   # P3 KM1
    (6500 - B, 10000, 6500 + B, 10600),   # BV1 KM2
    (5000, 14000 - B, 5600, 14000 + B),   # BV1 KM1
]


def slide_h(x1, x2, yc, n, L="A-DOOR-WIND"):
    w = (x2 - x1) / n
    for i in range(n):
        off = 25 if i % 2 == 0 else -25
        a = x1 + i * w - (40 if i else 0)
        b = x1 + (i + 1) * w + (40 if i < n - 1 else 0)
        rect(a, yc + off - 15, b, yc + off + 15, L)
    arrow(x1 + w * 0.6, yc - 260, x1 + w * 1.4, yc - 260, L, 120)


def slide_v(y1, y2, xc, n, L="A-DOOR-WIND"):
    w = (y2 - y1) / n
    for i in range(n):
        off = 25 if i % 2 == 0 else -25
        a = y1 + i * w - (40 if i else 0)
        b = y1 + (i + 1) * w + (40 if i < n - 1 else 0)
        rect(xc + off - 15, a, xc + off + 15, b, L)


def tag(code, x, y, L="A-DOOR-WIND"):
    pl([(x - 260, y), (x, y + 170), (x + 260, y), (x, y - 170)], L, True)
    text(code, x, y, 130, L, just="mc")


if __name__ == "__main__":
    setup()
    zoom(-3500, -4500, 13500, 16800)
    c0 = count()
    plan_grid(0, "DENAH ARSITEKTUR, FURNITUR & LANSKAP", "SKALA 1:100  |  ZONA 1")
    refresh()
    n = walls(WALL_SEGS, OPENINGS)
    refresh()
    # pagar batas kavling (dinding tipis) + garis kavling
    rect(0, 0, 10000, 14000, "A-GRID")
    # jendela
    win_h(600, 3000, 4000); win_h(7000, 9400, 4000)
    win_v(8900, 10100, 0); win_v(12100, 13500, 0); win_v(5000, 7000, 10000)
    win_v(10000, 10600, 6500); win_h(5000, 5600, 14000)
    # pintu ayun (busur CCW berpusat di engsel)
    door(4400, 4075, 1200, 0, 90)          # P1 pivot ke dalam living
    door(4125, 8250, 900, 90, 180)         # P2 KT2
    door(4300, 11075, 900, 0, 90)          # P2 suite
    door(5275, 10750, 800, 270, 0)         # P3 KM2
    door(6300, 12075, 800, 180, 90)        # P3 KM1
    slide_h(6700, 9700, 8000, 3)           # PG1
    slide_v(8150, 9350, 6500, 2)           # pintu kaca koridor
    for code, x, y in [("P1", 5000, 3450), ("J1", 8200, 3450), ("J1", 10550, 6000),
                       ("PG1", 8200, 8550), ("P2", 3700, 8700), ("P2", 4750, 11500),
                       ("P3", 5700, 10350), ("P3", 5900, 12500), ("BV1", 6950, 10300),
                       ("BV1", 5300, 14450), ("P3", 6950, 8750)]:
        tag(code, x, y)
    print("tahap1a", "wall_parts", n, "count", c0, "->", count())
