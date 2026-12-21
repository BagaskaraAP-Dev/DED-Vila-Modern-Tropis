# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 1b: furnitur, saniter, lanskap, kolam, arsir, anotasi denah arsitektur."""
from ded_lib import *

F, PL, H, AN, FIN = "A-FURN-SAN", "A-POOL-LAND", "A-HATCH", "G-ANNO", "A-WALL-FIN"


def fix_km2_door():
    # pintu KM2 dibalik membuka ke luar (ke passage), ruang KM2 terlalu sempit
    for i in range(count() - 1, -1, -1):
        e = ms.Item(i)
        if e.Layer != "A-DOOR-WIND":
            continue
        if e.ObjectName == "AcDbArc":
            c = e.Center
            if abs(c[0] - (OX + 5275)) < 1 and abs(c[1] - 10750) < 1:
                e.Delete()
        elif e.ObjectName == "AcDbPolyline":
            co = e.Coordinates
            if abs(co[0] - (OX + 5275)) < 1 and abs(co[1] - 10750) < 1:
                e.Delete()
    door(5125, 10750, 800, 270, 180)


def kloset(x, y, up=True):
    """Kloset duduk: tangki 400x180 menempel dinding + mangkuk elips."""
    s = 1 if up else -1
    rect(x - 200, y, x + 200, y + s * 180, F)
    ellipse(x, y + s * 400, 180, 230, F)


def wastafel(x1, y1, x2, y2, n=1):
    rect(x1, y1, x2, y2, F)
    w = (x2 - x1) / n
    for k in range(n):
        cx = x1 + w * (k + 0.5)
        ellipse(cx, (y1 + y2) / 2, min(w * 0.35, 220), (y2 - y1) * 0.3, F)
        circle(cx, (y1 + y2) / 2, 25, F)


def fd(x, y):
    circle(x, y, 60, F); line(x - 60, y, x + 60, y, F); line(x, y - 60, x, y + 60, F)
    text("FD", x + 90, y - 60, 130, F)


def chair(cx, cy, s=450):
    rectc(cx, cy, s, s, F)


def car(cx, y0, w=1800, l=4200):
    x1, x2, y1, y2 = cx - w / 2, cx + w / 2, y0, y0 + l
    c = 250
    pl([(x1 + c, y1), (x2 - c, y1), (x2, y1 + c), (x2, y2 - c), (x2 - c, y2),
        (x1 + c, y2), (x1, y2 - c), (x1, y1 + c)], F, True)
    pl([(x1 + 150, y1 + 1300), (x2 - 150, y1 + 1300), (x2 - 220, y1 + 1900), (x1 + 220, y1 + 1900)], F, True)
    rect(x1 + 200, y1 + 1900, x2 - 200, y1 + 3300, F)
    pl([(x1 + 220, y1 + 3300), (x2 - 220, y1 + 3300), (x2 - 160, y1 + 3700), (x1 + 160, y1 + 3700)], F, True)
    for wy in (y1 + 700, y2 - 800):
        rect(x1 - 60, wy - 300, x1 + 140, wy + 300, F); rect(x2 - 140, wy - 300, x2 + 60, wy + 300, F)
    rect(x1 - 180, y1 + 1700, x1, y1 + 1850, F); rect(x2, y1 + 1700, x2 + 180, y1 + 1850, F)


if __name__ == "__main__":
    zoom(-3500, -4500, 13500, 16800)
    c0 = count()
    fix_km2_door()

    # --- 1. Carport: tali air beton sikat + mobil + stepping stone samping
    grid(75, 0, 3500, 3925, 1000, H)
    hatch(75, 0, 3500, 3925, 350, H, 45)
    car(1650, -275)
    for y in (500, 1300, 2100):
        rect(3050, y, 3450, y + 600, PL)
    text("CARPORT", 1750, 2000, 180, AN, just="mc"); elev(400, 300, "-0.25")

    # --- 2. Teras foyer, stepping stone, kolam koi, taman tropis
    rect(3500, 2200, 6500, 3925, PL)
    grid(3500, 2200, 6500, 3925, 600, H)
    for y in (300, 900, 1500):
        rect(4600, y, 5400, y + 400, PL)
    text("TERAS FOYER", 5000, 3050, 180, AN, just="mc"); elev(3700, 2450, "-0.05")
    rect(6800, 500, 9700, 2700, PL); rect(6900, 600, 9600, 2600, PL)
    waves(6900, 600, 9600, 2600, H)
    text("KOLAM KOI", 8250, 1650, 180, AN, just="mc"); elev(6950, 2900, "-0.30")
    tree(7350, 3300, 550, PL, 10); tree(9450, 3250, 500, PL, 8)
    tree(3950, 900, 450, PL, 8); tree(6150, 600, 400, PL, 8)
    for cx, cy in ((9800, 300), (6600, 1800), (3850, 1900)):
        circle(cx, cy, 180, PL); circle(cx, cy, 110, PL)
    text("TAMAN TROPIS", 8250, 3200, 150, AN, just="mc")

    # --- 3. Dry kitchen, island, kisi ulin
    rect(75, 4600, 675, 7325, F); rect(75, 7325, 2400, 7925, F)
    wastafel(130, 5300, 620, 6500, 2)
    rect(900, 7375, 1500, 7875, F)
    for cx, cy in ((1050, 7500), (1350, 7500), (1050, 7750), (1350, 7750)):
        circle(cx, cy, 95, F)
    rect(2400, 7225, 3100, 7925, F); line(2400, 7225, 3100, 7925, F); line(2400, 7925, 3100, 7225, F)
    text("KULKAS", 2750, 7000, 130, F, just="mc")
    rect(1300, 5550, 3100, 6250, F); text("ISLAND 1800x700", 2200, 5900, 130, F, just="mc")
    for x in (1700, 2200, 2700):
        circle(x, 5200, 200, F)
    x = 400
    while x <= 3160:
        rect(x, 3700, x + 40, 3850, FIN); x += 150
    text("KISI ULIN", 1800, 3450, 130, FIN, just="mc")
    text("DRY KITCHEN & PANTRY", 1750, 6600, 180, AN, just="mc"); elev(2800, 4400, "%%p0.00")

    # --- 4. Living, dining, lounge
    rect(4000, 6250, 5800, 7150, F)
    for xx in (4400, 4900, 5400):
        chair(xx, 6025); chair(xx, 7375)
    circle(4900, 6700, 300, "E-POWER-LIGHT")
    pl([(7200, 7700), (9900, 7700), (9900, 5600), (9100, 5600), (9100, 6900), (7200, 6900)], F, True)
    line(7200, 7550, 9750, 7550, F); line(9750, 7550, 9750, 5600, F)
    for xx in (7900, 8600):
        line(xx, 6900, xx, 7550, F)
    rect(7700, 5900, 8900, 6500, F)
    rect(7400, 4150, 9200, 4550, F); text("CREDENZA TV", 8300, 4350, 130, F, just="mc")
    text("OPEN-PLAN LIVING", 6800, 5500, 180, AN, just="mc")
    text("& DINING", 4900, 5500, 180, AN, just="mc"); elev(6200, 4400, "%%p0.00")

    # --- 5. KT 2
    rect(1400, 8925, 3000, 10925, F); rect(1400, 10325, 3000, 10925, F)
    rect(1500, 10450, 2150, 10850, F); rect(2250, 10450, 2900, 10850, F)
    line(1400, 9700, 3000, 9900, F)
    rect(900, 10475, 1350, 10925, F); rect(3050, 10475, 3500, 10925, F)
    rect(75, 9100, 675, 10300, F); circle(950, 9700, 220, F)
    rect(400, 8075, 2400, 8675, F); line(400, 8075, 2400, 8675, F); line(400, 8675, 2400, 8075, F)
    text("KT 2 (GUEST)", 2200, 9400, 180, AN, just="mc"); elev(3200, 9500, "%%p0.00")

    # --- 6. Koridor skylight, passage, KM 2
    rect(4400, 8050, 6200, 9450, "A-ROOF"); line(4400, 8050, 6200, 9450, "A-ROOF"); line(4400, 9450, 6200, 8050, "A-ROOF")
    text("KORIDOR", 5350, 8750, 180, AN, just="mc")
    text("(SKYLIGHT DI ATAS)", 5350, 8450, 130, AN, just="mc")
    grid(5275, 9575, 6425, 10925, 600, H)
    wastafel(5350, 9575, 5850, 10000)
    kloset(6150, 9575)
    pl([(5700, 10925), (5700, 10300), (6425, 10300)], FIN)
    pl([(5720, 10925), (5720, 10320), (6425, 10320)], FIN)
    fd(6060, 10610)
    text("KM 2", 5700, 10100, 160, AN, just="mc"); elev(5350, 10800, "-0.05")
    text("-0.07", 5900, 10450, 130, AN)
    text("PASSAGE", 4700, 10250, 130, AN, just="mc", rot=90)

    # --- 7. Master suite, WIC, KM 1
    rect(1100, 11925, 3100, 13925, F); rect(1100, 13325, 3100, 13925, F)
    rect(1250, 13450, 2050, 13850, F); rect(2150, 13450, 2950, 13850, F)
    line(1100, 12700, 3100, 12900, F)
    rect(550, 13475, 1050, 13925, F); rect(3150, 13475, 3650, 13925, F)
    rect(1000, 11075, 3000, 11500, F); text("CREDENZA", 2000, 11290, 130, F, just="mc")
    text("MASTER BEDROOM", 2100, 12450, 180, AN, just="mc"); elev(3500, 12300, "%%p0.00")
    rect(5875, 11075, 6425, 11925, F); line(5875, 11500, 6425, 11500, F)
    for yy in range(11150, 11900, 120):
        line(5950, yy, 6350, yy, F)
    text("WIC", 5300, 11500, 160, AN, just="mc")
    grid(4275, 12075, 6425, 13925, 600, H)
    wastafel(4275, 12075, 5450, 12575, 2)
    ellipse(4650, 13250, 300, 580, F); ellipse(4650, 13250, 230, 500, F)
    kloset(5250, 13925, up=False)
    pl([(5450, 13925), (5450, 13000), (6425, 13000)], FIN)
    pl([(5470, 13925), (5470, 13020), (6425, 13020)], FIN)
    fd(5940, 13460); fd(5000, 12800)
    text("KM 1 (ENSUITE)", 5350, 12750, 150, AN, just="mc"); elev(4400, 12700, "-0.05")

    # --- 8. Pool deck, plunge pool, filter, bambu
    boards(6575, 8075, 9600, 8600, 200, H, vertical=True)
    boards(6575, 8600, 7100, 13600, 200, H)
    rect(7100, 8600, 9600, 13600, PL); rect(7250, 8750, 9450, 13450, PL)
    y = 8750
    while y < 13450:
        line(7100, y, 7250, y, PL); line(9450, y, 9600, y, PL); y += 200
    x = 7250
    while x < 9450:
        line(x, 8600, x, 8750, PL); line(x, 13450, x, 13600, PL); x += 200
    waves(7250, 9500, 9450, 13450, H)
    for yy in (8900, 9150, 9400):
        line(7250, yy, 8050, yy, PL)
    circle(7350, 9500, 40, PL); circle(7950, 9500, 40, PL)
    rect(7100, 13600, 9600, 13925, PL); text("R. FILTER", 8350, 13760, 130, AN, just="mc")
    rect(9600, 8075, 9925, 13925, PL)
    for yy in range(8400, 13800, 450):
        circle(9760, yy, 110, PL); circle(9760, yy, 50, PL)
    for y0 in (9700, 11700):
        rect(6590, y0, 7090, y0 + 1800, F); line(6590, y0 + 450, 7090, y0 + 450, F)
    rect(9300, 8075, 9600, 8600, F); circle(9450, 8340, 90, F); text("OS", 9450, 8700, 130, F, just="mc")
    text("PLUNGE POOL 2500x5000", 8350, 11200, 180, AN, just="mc")
    text("MUKA AIR -0.15 / DASAR -1.40", 8350, 10850, 140, AN, just="mc")
    text("TIMBER DECK", 6830, 12500, 130, AN, just="mc", rot=90); elev(6700, 8300, "-0.03")

    # --- Kompas, potongan, dimensi rantai lapis 1 (bukaan)
    circle(13300, 1200, 650, AN)
    pl([(13300, 1950), (13050, 700), (13300, 950), (13550, 700)], AN, True)
    text("U", 13300, 2150, 240, AN, just="mc")
    for x0, x1 in ((-1200, 600), (9400, 11200)):
        line(x0, 12200, x1, 12200, AN)
    for xx in (-1400, 11400):
        circle(xx, 12200, 350, AN); text("A", xx, 12200, 240, AN, just="mc")
        arrow(xx, 12550, xx, 13200, AN, 200)
    for y0, y1 in ((-1200, 200), (13800, 15200)):
        line(5000, y0, 5000, y1, AN)
    for yy in (-1400, 15400):
        circle(5000, yy, 350, AN); text("B", 5000, yy, 240, AN, just="mc")
        arrow(5350, yy, 6000, yy, AN, 200)
    chain_h([0, 600, 3000, 4400, 5600, 7000, 9400, 10000], 4000, -550)
    chain_v([4000, 8900, 10100, 12100, 13500, 14000], 0, -550)
    print("tahap1b count", c0, "->", count())
