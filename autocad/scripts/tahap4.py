# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 4: denah instalasi MEP, plumbing & elektrikal (X0 = 52500)."""
import math
from ded_lib import *
from tahap1a import WALL_SEGS, OPENINGS

X0 = 52500
MP, EL, REF, AN = "M-PLUMB", "E-POWER-LIGHT", "A-HATCH", "G-ANNO"


def X(x):
    return X0 + x


def pipe(pts, label=None, at=0, style=None):
    e = pl([(X(x), y) for x, y in pts], MP)
    if style:
        dashed(e, style, 10)
    if label:
        (x1, y1), (x2, y2) = pts[at], pts[at + 1]
        rot = 90 if abs(x2 - x1) < abs(y2 - y1) else 0
        text(label, X((x1 + x2) / 2) + (90 if rot else 0), (y1 + y2) / 2 + (0 if rot else 70), 110, MP, rot=rot)
    return e


def box(x, y, w, h, s):
    rectc(X(x), y, w, h, MP); line(X(x) - w / 2, y - h / 2, X(x) + w / 2, y + h / 2, MP)
    text(s, X(x), y - h / 2 - 180, 130, MP, just="mc")


def downlight(x, y):
    circle(X(x), y, 110, EL)
    d = 110 * 0.707
    line(X(x) - d, y - d, X(x) + d, y + d, EL); line(X(x) - d, y + d, X(x) + d, y - d, EL)


def switch(x, y, n=1):
    circle(X(x), y, 45, EL)
    for k in range(n):
        a = math.radians(60 + 25 * k)
        line(X(x), y, X(x) + 220 * math.cos(a), y + 220 * math.sin(a), EL)


def outlet(x, y):
    circle(X(x), y, 90, EL); line(X(x) - 90, y, X(x) + 90, y, EL)
    line(X(x) - 40, y + 30, X(x) - 40, y + 70, EL); line(X(x) + 40, y + 30, X(x) + 40, y + 70, EL)


def ac(x, y, pk, vertical=False):
    if vertical:
        rectc(X(x), y, 250, 900, EL)
    else:
        rectc(X(x), y, 900, 250, EL)
    text("AC " + pk, X(x), y + (0 if vertical else 260), 120, EL, just="mc")


def wire(x1, y1, x2, y2, bulge=0.25):
    """Busur lengkung wiring antar dua titik (sagitta = bulge x panjang tali)."""
    c = math.hypot(x2 - x1, y2 - y1)
    s = bulge * c
    r = (c * c / 4 + s * s) / (2 * s)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    nx, ny = -(y2 - y1) / c, (x2 - x1) / c
    cx, cy = mx - nx * (r - s), my - ny * (r - s)
    a1 = math.degrees(math.atan2(y1 - cy, x1 - cx))
    a2 = math.degrees(math.atan2(y2 - cy, x2 - cx))
    arc(X(cx), cy, r, a2, a1, EL) if (a1 - a2) % 360 < 180 else arc(X(cx), cy, r, a1, a2, EL)


if __name__ == "__main__":
    zoom(X0 - 3500, -4500, X0 + 13500, 16800)
    c0 = count()
    plan_grid(X0, "DENAH INSTALASI MEP: PLUMBING & ELEKTRIKAL", "SKALA 1:100  |  ZONA 4")
    walls([(X(a), b, X(c), d) for a, b, c, d in WALL_SEGS],
          [(X(a), b, X(c), d) for a, b, c, d in OPENINGS], REF)
    for r in ((130, 5300, 620, 6500), (5350, 9575, 5850, 10000), (4275, 12075, 5450, 12575)):
        rect(X(r[0]), r[1], X(r[2]), r[3], REF)
    for x, y in ((6150, 9950), (5250, 13500)):
        ellipse(X(x), y, 180, 230, REF)
    ellipse(X(4650), 13250, 300, 580, REF)
    rect(X(7100), 8600, X(9600), 13600, REF)
    refresh()

    # --- air bersih PVC AW 3/4"
    box(700, 1100, 1300, 1300, "GWT 2000L")
    circle(X(700), 1100, 600, MP)
    box(700, 2500, 500, 400, "POMPA BOOSTER")
    box(150, 300, 300, 300, "METER AIR")
    pipe([(150, 450), (150, 1100), (50, 1100)], "PVC AW %%c3/4\"")
    pipe([(700, 2700), (700, 3800), (250, 3800), (250, 5900)], 'AIR BERSIH PVC AW %%c3/4"', 1)
    pipe([(250, 3800), (3700, 3800), (3700, 9200), (5600, 9200), (5600, 9700)])
    pipe([(3700, 9200), (3700, 12300), (4800, 12300)])
    pipe([(5600, 9200), (6600, 9200), (6600, 8340), (9450, 8340)])
    pipe([(6600, 9200), (6600, 13760), (8350, 13760)], "KE R. POMPA/SAND FILTER", 0)
    # --- air bekas/kotor PVC AW 3" -> GT -> BK -> drainase
    box(400, 3450, 500, 400, "GT")
    box(400, 1900, 400, 400, "BK1")
    box(3300, 1900, 400, 400, "BK2")
    box(9800, 1200, 400, 400, "BK3")
    pipe([(250, 5900), (400, 5900), (400, 3650)], None, style="DASHED")
    pipe([(400, 3250), (400, 2100)], 'AIR KOTOR PVC AW %%c3"', 0, "DASHED")
    pipe([(600, 1900), (3100, 1900)], None, style="DASHED")
    pipe([(6060, 10610), (6300, 10610), (6300, 4300), (9800, 4300), (9800, 1400)],
         'AIR KOTOR PVC AW %%c3"', 1, "DASHED")
    pipe([(5940, 13460), (6300, 13460), (6300, 10610)], None, style="DASHED")
    pipe([(4650, 13250), (4650, 12800), (5000, 12800), (6300, 12800)], None, style="DASHED")
    pipe([(5600, 9800), (6300, 9800)], None, style="DASHED")
    pipe([(3500, 1900), (6400, 1900), (6400, -300)], None, style="DASHED")
    pipe([(9800, 1000), (9800, -300)], None, style="DASHED")
    line(X(-500), -300, X(10500), -300, MP); text("SALURAN DRAINASE KOTA", X(7000), -520, 120, MP)
    # --- limbah padat PVC AW 4" -> BST -> SR
    circle(X(5900), 1300, 600, MP); circle(X(5900), 1300, 520, MP)
    text("BST %%c1200", X(5900), 1300, 130, MP, just="mc")
    circle(X(4100), 600, 500, MP); hatch(X(3700), 300, X(4500), 900, 150, MP, 45)
    text("SR %%c1000", X(4100), -120, 130, MP, just="mc")
    pipe([(5250, 13500), (5100, 13500), (5100, 9950), (6150, 9950)], None, style="HIDDEN")
    pipe([(5100, 9950), (5100, 2400), (5900, 1900)], 'LIMBAH PVC AW %%c4"', 0, "HIDDEN")
    pipe([(5300, 1300), (4600, 600)], None, style="HIDDEN")
    refresh()

    # --- elektrikal
    rectc(X(3700), 4250, 450, 160, EL); hatch(X(3475), 4170, X(3925), 4330, 60, EL, 45)
    text("MDP", X(3700), 4500, 130, EL, just="mc")
    lamps = [(1200, 5000), (2500, 5000), (1200, 7000), (2500, 7000), (7000, 5000), (8800, 5000),
             (7000, 7000), (8800, 7000), (1500, 9500), (3000, 9500), (5000, 8700), (5900, 8700),
             (4700, 10300), (5850, 10300), (1500, 12500), (3000, 12500), (5300, 13200), (5300, 11500),
             (1200, 2000), (2400, 2000), (4500, 3100), (5600, 3100)]
    for x, y in lamps:
        downlight(x, y)
    circle(X(4900), 6700, 320, EL); circle(X(4900), 6700, 180, EL)
    for k in range(8):
        a = math.radians(45 * k)
        line(X(4900) + 180 * math.cos(a), 6700 + 180 * math.sin(a),
             X(4900) + 320 * math.cos(a), 6700 + 320 * math.sin(a), EL)
    text("CHANDELIER", X(4900), 7150, 110, EL, just="mc")
    for x in (4200, 5800):
        rectc(X(x), 3850, 200, 100, EL); text("WL", X(x), 3600, 110, EL, just="mc")
    for k, y in enumerate((10000, 11500, 13000)):
        circle(X(7300), y, 100, EL); circle(X(7300), y, 50, EL)
        text("UW-LED", X(7480), y - 50, 110, EL)
    for x, y in ((7000, 300), (9300, 3600), (6600, 3600), (9800, 13800), (6800, 8300)):
        circle(X(x), y, 90, EL); line(X(x) - 130, y, X(x) + 130, y, EL)
    switches = [(3850, 4350, 2), (4350, 8350, 1), (4400, 11250, 2), (5100, 10600, 1), (6300, 12300, 1)]
    for x, y, n in switches:
        switch(x, y, n)
    for x, y in ((150, 4900), (3200, 7800), (9800, 6500), (150, 10500), (3800, 13800), (4350, 12200)):
        outlet(x, y)
    ac(8300, 7750, "1.5 PK"); ac(2100, 13800, "1.5 PK"); ac(150, 9500, "1 PK", vertical=True)
    wire(3850, 4350, 2500, 5000); wire(2500, 5000, 1200, 5000); wire(1200, 5000, 1200, 7000)
    wire(1200, 7000, 2500, 7000); wire(3850, 4350, 7000, 5000, 0.15); wire(7000, 5000, 8800, 5000)
    wire(8800, 5000, 8800, 7000); wire(8800, 7000, 7000, 7000); wire(3850, 4350, 4900, 6700, 0.2)
    wire(4350, 8350, 3000, 9500); wire(3000, 9500, 1500, 9500); wire(4350, 8350, 5000, 8700)
    wire(5000, 8700, 5900, 8700); wire(4400, 11250, 3000, 12500); wire(3000, 12500, 1500, 12500)
    wire(5100, 10600, 4700, 10300); wire(6300, 12300, 5300, 13200); wire(4400, 11250, 5300, 11500)
    wire(3850, 4350, 4500, 3100, 0.2); wire(4500, 3100, 5600, 3100)
    leader(X(3700), 4250, X(2300), 3000, "MCB BOX (MDP)", EL)
    print("tahap4 count", c0, "->", count())
