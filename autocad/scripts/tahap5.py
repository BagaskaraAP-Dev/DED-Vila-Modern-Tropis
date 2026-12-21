# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 5: Zona 5A tampak depan + Zona 5B potongan melintang A-A."""
import random
from ded_lib import *

Y0 = -11500.0
W, FIN, DW, RF, AN, SF, CB, SH, PL, F = ("A-WALL", "A-WALL-FIN", "A-DOOR-WIND", "A-ROOF", "G-ANNO",
                                         "S-FOUND", "S-COL-BEAM", "S-HATCH", "A-POOL-LAND", "A-FURN-SAN")


def Y(e):
    """Elevasi (m) -> koordinat Y gambar."""
    return Y0 + e * 1000.0


def vgrid(X0, labels="ABCD"):
    for x, lab in zip((0, 3500, 6500, 10000), labels):
        e = line(X0 + x, -12000, X0 + x, -5950, "A-GRID"); dashed(e, "CENTER", 10)
        bubble(X0 + x, -5600, lab)


def flags(x, levels, side=1):
    for e, lab in levels:
        elev_flag(x, Y(e), lab, AN, side)


def palm(cx, base, h, L=PL):
    line(cx, base, cx + 80, base + h, L); line(cx + 60, base, cx + 140, base + h, L)
    top = (cx + 110, base + h)
    for a0, a1 in ((20, 160), (200, 340), (60, 170), (10, 120), (110, 250)):
        arc(top[0], top[1] - 300, 700, a0 / 2 + 20, a1 / 2 + 20, L)
    for k in range(7):
        a = math.radians(15 + k * 25)
        line(top[0], top[1], top[0] + 900 * math.cos(a), top[1] - 200 + 500 * math.sin(a) - 300, L)


def bush(cx, base, r, L=PL, seed=1):
    rnd = random.Random(seed)
    for k in range(5):
        circle(cx + rnd.uniform(-r, r), base + r * 0.6 + rnd.uniform(0, r * 0.6), r * rnd.uniform(0.45, 0.7), L)


def batukali(x, ybot, ytop, wb=700, wt=300, L=SF):
    pl([(x - wb / 2, ybot), (x + wb / 2, ybot), (x + wt / 2, ytop), (x - wt / 2, ytop)], L, True)
    rnd = random.Random(int(x))
    h = ytop - ybot
    for k in range(5):
        t = rnd.uniform(0.15, 0.85)
        w = wb - (wb - wt) * t
        cx = x + rnd.uniform(-w / 4, w / 4)
        cy = ybot + h * t
        r = rnd.uniform(50, 90)
        pl([(cx - r, cy - r * 0.6), (cx + r * 0.8, cy - r * 0.7), (cx + r, cy + r * 0.5), (cx - r * 0.6, cy + r * 0.7)], SH, True)


def footplat(x, L=SF):
    """FP1 di -1.60: pasir 100, lantai kerja 50, pelat 300, pedestal 300x300."""
    rect(x - 700, Y(-1.75), x + 700, Y(-1.65), SH); hatch(x - 700, Y(-1.75), x + 700, Y(-1.65), 60, SH, 135)
    rect(x - 650, Y(-1.65), x + 650, Y(-1.60), L)
    rect(x - 600, Y(-1.60), x + 600, Y(-1.30), L); hatch(x - 600, Y(-1.60), x + 600, Y(-1.30), 120, SH, 45)
    rect(x - 150, Y(-1.30), x + 150, Y(-0.35), CB)


def zone5a():
    X0 = 0
    vgrid(X0)
    line(-1500, Y(-0.25), 11500, Y(-0.25), SF)
    soil(-1500, Y(-0.25) - 600, 11500, Y(-0.25), SH, 300)
    line(0, Y(0), 10000, Y(0), W)
    # badan bangunan + fascia dak + parapet + tali air
    rect(0, Y(0), 10000, Y(3.90), W)
    rect(-150, Y(3.90), 10150, Y(4.50), W)
    line(-150, Y(4.20) - 15, 10150, Y(4.20) - 15, W); line(-150, Y(4.20) + 15, 10150, Y(4.20) + 15, W)
    hatch(-150, Y(3.90) - 120, 10150, Y(3.90), 60, "A-HATCH", 0)
    # kanopi kantilever +3.10 di atas carport & foyer
    rect(-300, Y(3.10), 6500, Y(3.25), RF)
    for x in (0, 3500):
        rect(x - 75, Y(-0.25), x + 75, Y(3.10), CB)
    # jendela dapur + kisi ulin vertikal tiap 150
    rect(600, Y(0.90), 3000, Y(3.00), DW)
    x = 400
    while x <= 3160:
        rect(x, Y(-0.05), x + 40, Y(3.10), FIN); x += 150
    # pintu pivot P1 1200x2600
    rect(4400, Y(0), 5600, Y(2.60), DW); rect(4450, Y(0), 5550, Y(2.55), DW)
    boards(4450, Y(0), 5550, Y(2.55), 100, "A-HATCH", vertical=True)
    rect(5350, Y(0.70), 5390, Y(1.90), DW)
    # J1 curtain glass 2400x2400 + mullion + refleksi
    rect(7000, Y(0), 9400, Y(2.40), DW); line(8200, Y(0), 8200, Y(2.40), DW)
    line(7000, Y(2.10), 9400, Y(2.10), DW)
    for k in range(3):
        line(7200 + k * 300, Y(0.30), 7700 + k * 300, Y(1.60), "A-HATCH")
        line(8400 + k * 300, Y(0.30), 8900 + k * 300, Y(1.60), "A-HATCH")
    # dinding aksen batu alam (susun sirih) + lampu fasad
    stone(5600, Y(0), 7000, Y(3.90), "A-HATCH", seed=11)
    stone(9400, Y(0), 10000, Y(3.90), "A-HATCH", seed=12)
    for x in (4200, 5800):
        rect(x - 60, Y(2.00), x + 60, Y(2.35), "E-POWER-LIGHT")
    # foyer step -0.05, carport -0.25
    line(3500, Y(-0.05), 6500, Y(-0.05), W)
    # vegetasi tropis
    palm(7600, Y(-0.30), 3600); palm(9500, Y(-0.30), 3000)
    bush(6800, Y(-0.25), 450, seed=3); bush(9900, Y(-0.25), 400, seed=4); bush(3800, Y(-0.25), 350, seed=5)
    # mobil (tampak belakang, sederhana)
    pl([(800, Y(-0.25) + 150), (800, Y(0.55)), (1000, Y(0.85)), (1250, Y(1.30)), (2300, Y(1.30)),
        (2550, Y(0.85)), (2750, Y(0.55)), (2750, Y(-0.25) + 150)], F, True)
    rect(1250, Y(0.95), 2300, Y(1.25), F)
    for x in (900, 2450):
        rect(x, Y(-0.25), x + 200, Y(-0.25) + 250, F)
    flags(10600, [(-0.25, "-0.25"), (-0.05, "-0.05"), (0, "%%p0.00"), (3.10, "+3.10"),
                  (3.90, "+3.90"), (4.50, "+4.50")])
    chain_v([Y(-0.25), Y(0), Y(3.10), Y(3.90), Y(4.50)], 10150, 12000)
    for t, x in (("P1", 5000), ("J1", 8200)):
        text(t, x, Y(2.75), 140, DW, just="mc")
    zone_title(X0, -14500, "TAMPAK DEPAN / FASAD SELATAN", "SKALA 1:100  |  ZONA 5A")


def zone5b():
    X0 = 17500
    vgrid(X0)
    gnd = Y(-0.25)
    line(X0 - 1500, gnd, X0 + 11500, gnd, SF)
    # tanah urug + arsir tanah di zona kosong
    for a, b in ((-1500, -650), (700, 3450), (3600, 4150), (4300, 6400), (10000 + 400, 11500)):
        soil(X0 + a, Y(-2.2), X0 + b, gnd - 60, SH, 320)
    # pondasi footplat & batu kali
    for x in (0, 3500, 6500):
        footplat(X0 + x)
    for x in (4200, 10000):
        batukali(X0 + x, Y(-0.90), Y(-0.40))
        rect(X0 + x - 350, Y(-1.00), X0 + x + 350, Y(-0.90), SH)
    # sloof SL1 + pelat lantai + keramik
    for x in (0, 4200, 6500, 10000):
        rect(X0 + x - 100, Y(-0.35), X0 + x + 100, Y(0) - 30, CB)
    rect(X0 + 75, Y(-0.12), X0 + 4125, Y(0) - 30, CB); hatch(X0 + 75, Y(-0.12), X0 + 4125, Y(0) - 30, 70, SH, 45)
    rect(X0 + 4275, Y(-0.17), X0 + 6425, Y(-0.05) - 30, CB)
    line(X0 + 75, Y(0), X0 + 4125, Y(0), W); line(X0 + 4275, Y(-0.05), X0 + 6425, Y(-0.05), W)
    rect(X0 - 1500, Y(-0.30), X0 - 75, gnd, SH)
    # dinding terpotong: A (jendela master), 4200 partisi, 6500 dinding sayap
    rect(X0 - 75, Y(0), X0 + 75, Y(0.90), W); rect(X0 - 75, Y(3.00), X0 + 75, Y(3.78), W)
    rect(X0 - 40, Y(0.90), X0 + 40, Y(3.00), DW); line(X0, Y(0.90), X0, Y(3.00), DW)
    for x in (4200, 6500):
        rect(X0 + x - 75, Y(0 if x == 4200 else -0.05), X0 + x + 75, Y(3.45), W)
        hatch(X0 + x - 75, Y(0), X0 + x + 75, Y(3.45), 120, SH, 45)
    # balok B1 terpotong + pelat dak + screed + parapet
    for x in (0, 3500, 6500):
        rect(X0 + x - 125, Y(3.45), X0 + x + 125, Y(3.90), CB)
        hatch(X0 + x - 125, Y(3.45), X0 + x + 125, Y(3.90), 70, SH, 45)
    rect(X0 - 75, Y(3.78), X0 + 6575, Y(3.90), CB); hatch(X0 - 75, Y(3.78), X0 + 6575, Y(3.90), 90, SH, 45)
    pl([(X0 - 75, Y(3.90)), (X0 + 3250, Y(3.97)), (X0 + 6575, Y(3.90))], RF)
    for x in (-75, 6425):
        rect(X0 + x, Y(3.90), X0 + x + 150, Y(4.50), W)
    rd = arrow(X0 + 2300, Y(4.05), X0 + 600, Y(3.96), RF, 150)
    text("SCREED 2% KE RD", X0 + 1000, Y(4.10), 130, RF)
    # plafon
    line(X0 + 75, Y(3.50), X0 + 4125, Y(3.50), "A-HATCH"); text("PLAFON GYPSUM +3.50", X0 + 400, Y(3.30), 120, AN)
    line(X0 + 4275, Y(3.20), X0 + 6425, Y(3.20), "A-HATCH"); text("PLAFON MR +3.20", X0 + 4400, Y(3.00), 120, AN)
    for x in range(400, 4100, 900):
        line(X0 + x, Y(3.50), X0 + x, Y(3.78), "A-HATCH")
    # siluet tempat tidur master + headboard
    rect(X0 + 1050, Y(0), X0 + 3150, Y(1.20), F); rect(X0 + 1100, Y(0), X0 + 3100, Y(0.30), F)
    rect(X0 + 1100, Y(0.30), X0 + 3100, Y(0.55), F)
    # KM1: vanity + wastafel, bathtub, partisi kaca
    rect(X0 + 4275, Y(0.70), X0 + 5450, Y(0.85), F); ellipse(X0 + 4700, Y(0.80), 200, 60, F)
    rect(X0 + 4350, Y(-0.05), X0 + 5400, Y(0.70), F)
    pl([(X0 + 4350, Y(0.50)), (X0 + 4450, Y(-0.05)), (X0 + 4950, Y(-0.05)), (X0 + 5050, Y(0.50))], F)
    e = line(X0 + 5450, Y(-0.05), X0 + 5450, Y(2.10), FIN); line(X0 + 5470, Y(-0.05), X0 + 5470, Y(2.10), FIN)
    rect(X0 + 5000, Y(1.10), X0 + 5400, Y(1.70), F)
    # plunge pool: lantai 200 di -1.60, dinding RW1 200, air -0.15, deck -0.03
    px1, px2 = X0 + 7100, X0 + 9600
    pl([(px1 - 200, Y(-0.03)), (px1 - 200, Y(-1.60)), (px2 + 200, Y(-1.60)), (px2 + 200, Y(-0.03)),
        (px2, Y(-0.03)), (px2, Y(-1.40)), (px1, Y(-1.40)), (px1, Y(-0.03))], CB, True)
    for a in ((px1 - 200, Y(-1.40), px1, Y(-0.03)), (px2, Y(-1.40), px2 + 200, Y(-0.03)),
              (px1 - 200, Y(-1.60), px2 + 200, Y(-1.40))):
        hatch(*a, 70, SH, 45)
    line(px1, Y(-0.15), px2, Y(-0.15), PL)
    waves(px1, Y(-1.30), px2, Y(-0.20), PL, 600, 300, 100)
    rect(px1 - 350, Y(-0.18), px1 - 200, Y(-0.03), PL); line(px1 - 350, Y(-0.03), px1, Y(-0.03), PL)
    text("GUTTER OVERFLOW", px1 - 1000, Y(0.25), 120, AN)
    rect(X0 + 6425, Y(-0.08), px1 - 350, Y(-0.03), PL)
    boards(X0 + 6425, Y(-0.08), px1 - 350, Y(-0.03), 200, "A-HATCH", vertical=True)
    text("DECK ULIN -0.03", X0 + 6450, Y(0.15), 120, AN)
    # dinding batas kanan + bambu
    rect(X0 + 9925, Y(-0.25), X0 + 10075, Y(2.50), W)
    for k, x in enumerate(range(9650, 9950, 70)):
        line(X0 + x, Y(-0.03), X0 + x + 20, Y(3.20 + (k % 3) * 0.25), PL)
    for k in range(6):
        arc(X0 + 9800, Y(2.6 + k * 0.15), 250, 200, 340, PL)
    text("BAMBU JEPANG", X0 + 10200, Y(2.80), 120, AN)
    # label ruang + elevasi
    text("MASTER BEDROOM", X0 + 2100, Y(2.00), 180, AN, just="mc")
    text("KM 1", X0 + 4900, Y(2.00), 180, AN, just="mc")
    text("PLUNGE POOL", X0 + 8350, Y(0.60), 180, AN, just="mc")
    leader(X0 + 3500, Y(3.70), X0 + 2700, Y(4.90), "B1 250x450", AN)
    leader(X0, Y(-1.45), X0 - 900, Y(-2.40), "FP1 1200x1200 t=300", AN)
    leader(X0 + 4200, Y(-0.70), X0 + 3000, Y(-2.40), "PONDASI BATU KALI", AN)
    leader(X0 + 6500, Y(-0.20), X0 + 5600, Y(-2.40), "SLOOF SL1 200x350", AN)
    leader(px2 + 100, Y(-1.00), X0 + 10800, Y(-1.80), "RW1 t=200", AN)
    flags(X0 - 1600, [(-1.60, "-1.60"), (-0.90, "-0.90"), (-0.25, "-0.25"), (0, "%%p0.00"),
                      (3.20, "+3.20"), (3.50, "+3.50"), (3.90, "+3.90"), (4.50, "+4.50")], side=-1)
    flags(X0 + 10700, [(-1.40, "-1.40"), (-0.15, "-0.15"), (-0.03, "-0.03")])
    zone_title(X0, -14500, "POTONGAN MELINTANG A-A", "SKALA 1:100  |  ZONA 5B  |  MEMOTONG Y = 12200")


if __name__ == "__main__":
    zoom(-3000, -15500, 31000, -4500)
    c0 = count()
    zone5a()
    refresh()
    c1 = count()
    zone5b()
    print("tahap5 count", c0, "->", c1, "->", count())
