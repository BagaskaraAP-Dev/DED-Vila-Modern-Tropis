# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 6: Zona 6A potongan memanjang B-B + Zona 6B tampak belakang (poolside)."""
from ded_lib import *
from tahap5 import Y, flags, footplat, batukali, palm, bush, W, FIN, DW, RF, AN, SF, CB, SH, PL, F


def zone6a():
    S = 33000  # x gambar = S + y denah
    for y, lab in zip((0, 4000, 8000, 11000, 14000), "12345"):
        e = line(S + y, -12000, S + y, -5950, "A-GRID"); dashed(e, "CENTER", 10)
        bubble(S + y, -5600, lab)
    gnd = Y(-0.30)
    line(S - 1200, gnd, S + 2200, gnd, SF)
    for a, b in ((-1200, -650), (650, 900), (2100, 3600), (4400, 7600), (8400, 10600), (11400, 13600)):
        soil(S + a, Y(-2.3), S + b, Y(-0.45), SH, 320)
    # taman + stepping stone, BST terpotong
    for y0 in (300, 900, 1500):
        rect(S + y0, Y(-0.30), S + y0 + 400, Y(-0.25), PL)
    rect(S + 900, Y(-2.00), S + 2100, Y(-0.40), "M-PLUMB"); rect(S + 980, Y(-1.92), S + 2020, Y(-0.48), "M-PLUMB")
    line(S + 900, Y(-1.10), S + 2100, Y(-1.10), "M-PLUMB")
    text("BIO-SEPTICTANK %%c1200", S + 1500, Y(-2.25), 120, "M-PLUMB", just="mc")
    bush(S + 300, Y(-0.30), 350, seed=8)
    # teras foyer -0.05 + kanopi BK1 +3.10
    rect(S + 2200, Y(-0.20), S + 4000, Y(-0.05), CB); hatch(S + 2200, Y(-0.20), S + 4000, Y(-0.05), 70, SH, 45)
    rect(S + 1200, Y(3.10), S + 4000, Y(3.25), RF); hatch(S + 1200, Y(3.10), S + 4000, Y(3.25), 60, SH, 45)
    e = pl([(S + 1200, Y(3.25)), (S + 4000, Y(3.25)), (S + 4000, Y(3.50)), (S + 1200, Y(3.35))], CB, True)
    dashed(e, "DASHED", 8)
    text("KANOPI BK1 +3.10", S + 1500, Y(3.55), 120, AN)
    # pondasi FP1 di grid 2..5 (proyeksi) + batu kali di bawah dinding
    for y in (4000, 8000, 11000, 14000):
        footplat(S + y)
    for y in (11000, 12000):
        batukali(S + y, Y(-0.90), Y(-0.40))
    # sloof + pelat lantai
    for y in (4000, 8000, 11000, 12000, 14000):
        rect(S + y - 100, Y(-0.35), S + y + 100, Y(0) - 30, CB)
    rect(S + 4075, Y(-0.12), S + 11925, Y(0) - 30, CB); hatch(S + 4075, Y(-0.12), S + 11925, Y(0) - 30, 80, SH, 45)
    line(S + 4075, Y(0), S + 11925, Y(0), W)
    rect(S + 12075, Y(-0.17), S + 13925, Y(-0.05) - 30, CB); line(S + 12075, Y(-0.05), S + 13925, Y(-0.05), W)
    # dinding terpotong y=4000 (P1), 11000 (P2), 12000, 14000 (BV1)
    rect(S + 3925, Y(2.60), S + 4075, Y(3.45), W); rect(S + 3940, Y(0), S + 4060, Y(2.60), DW)
    rect(S + 10925, Y(2.40), S + 11075, Y(3.45), W); rect(S + 10950, Y(0), S + 11050, Y(2.40), DW)
    rect(S + 11925, Y(-0.05), S + 12075, Y(3.45), W); hatch(S + 11925, Y(0), S + 12075, Y(3.45), 120, SH, 45)
    rect(S + 13925, Y(-0.05), S + 14075, Y(2.00), W); rect(S + 13925, Y(2.45), S + 14075, Y(3.45), W)
    rect(S + 13950, Y(2.00), S + 14050, Y(2.45), DW)
    for y in (4000, 8000, 11000, 14000):
        rect(S + y - 125, Y(3.45), S + y + 125, Y(3.90), CB)
        hatch(S + y - 125, Y(3.45), S + y + 125, Y(3.90), 70, SH, 45)
    # pelat dak, bukaan skylight 8050..9450
    for a, b in ((3925, 8050), (9450, 14075)):
        rect(S + a, Y(3.78), S + b, Y(3.90), CB); hatch(S + a, Y(3.78), S + b, Y(3.90), 90, SH, 45)
    for y in (3925, 13925):
        rect(S + y, Y(3.90), S + y + 150, Y(4.50), W)
    # skylight: upstand + kaca tempered +4.15 + berkas cahaya
    rect(S + 7950, Y(3.90), S + 8050, Y(4.10), CB); rect(S + 9450, Y(3.90), S + 9550, Y(4.10), CB)
    pl([(S + 7950, Y(4.10)), (S + 9550, Y(4.15)), (S + 9550, Y(4.20)), (S + 7950, Y(4.15))], DW, True)
    for k in range(7):
        line(S + 8100 + k * 200, Y(3.85), S + 8700 + k * 200, Y(0.60), "A-HATCH")
    text("SKYLIGHT KACA TEMPERED +4.15", S + 7600, Y(4.45), 130, AN)
    # plafon living +3.60, WIC/KM +3.20
    line(S + 4075, Y(3.60), S + 7925, Y(3.60), "A-HATCH"); text("PLAFON +3.60", S + 4300, Y(3.40), 120, AN)
    line(S + 11075, Y(3.20), S + 13925, Y(3.20), "A-HATCH"); text("PLAFON MR +3.20", S + 12100, Y(3.00), 120, AN)
    # furnitur: meja makan + kursi, bathtub di belakang
    rect(S + 6250, Y(0.72), S + 7150, Y(0.77), F)
    for y in (6300, 7100):
        line(S + y, Y(0), S + y, Y(0.72), F)
    for y in (5800, 7400):
        rect(S + y - 225, Y(0.42), S + y + 225, Y(0.47), F)
        line(S + y - 200, Y(0), S + y - 200, Y(0.90), F); line(S + y + 200, Y(0), S + y + 200, Y(0.47), F)
    pl([(S + 12700, Y(0.55)), (S + 12800, Y(-0.05)), (S + 13800, Y(-0.05)), (S + 13900, Y(0.55))], F)
    # label ruang
    for s, y in (("TAMAN", 1100), ("TERAS", 3100), ("LIVING & DINING", 6000), ("KORIDOR", 8750),
                 ("PASSAGE", 10250), ("WIC", 11500), ("KM 1", 13000)):
        text(s, S + y, Y(1.80), 150, AN, just="mc")
    leader(S + 4000, Y(1.30), S + 4700, Y(2.20), "PINTU P1", AN)
    leader(S + 1500, Y(-1.30), S + 2700, Y(-2.60), "BST", AN)
    flags(S - 1400, [(-1.60, "-1.60"), (-0.30, "-0.30"), (-0.05, "-0.05"), (0, "%%p0.00"), (3.10, "+3.10"),
                     (3.60, "+3.60"), (3.90, "+3.90"), (4.15, "+4.15"), (4.50, "+4.50")], side=-1)
    zone_title(S, -14500, "POTONGAN MEMANJANG B-B", "SKALA 1:100  |  ZONA 6A  |  MEMOTONG X = 5000", 14000)


def zone6b():
    X0 = 52500  # dilihat dari utara: x gambar = X0 + (10000 - x denah)
    def M(x):
        return X0 + 10000 - x
    for x, lab in ((10000, "D"), (6500, "C"), (3500, "B"), (0, "A")):
        e = line(M(x), -12000, M(x), -5950, "A-GRID"); dashed(e, "CENTER", 10)
        bubble(M(x), -5600, lab)
    line(X0 - 1200, Y(-0.25), X0 + 11200, Y(-0.25), SF)
    soil(X0 - 1200, Y(-0.25) - 600, X0 + 11200, Y(-0.25), SH, 300)
    # sayap kamar (utara, y=14000): x denah 0..6500
    rect(M(6500), Y(-0.05), M(0), Y(3.90), W)
    rect(M(6575), Y(3.90), M(-75), Y(4.50), W)
    line(M(6575), Y(4.20), M(-75), Y(4.20), W)
    rect(M(5600), Y(2.00), M(5000), Y(2.45), DW)
    for k in range(4):
        line(M(5600), Y(2.05) + k * 100, M(5000), Y(2.05) + k * 100, DW)
    stone(M(4200), Y(-0.05), M(0), Y(1.20), "A-HATCH", seed=21)
    # fasad living (y=8000) di belakang kolam: x denah 6500..10000
    rect(M(10000), Y(0), M(6500), Y(3.90), W)
    rect(M(10075), Y(3.90), M(6500), Y(4.50), W); line(M(10075), Y(4.20), M(6500), Y(4.20), W)
    rect(M(9700), Y(0), M(6700), Y(2.60), DW)
    for x in (8700, 7700):
        line(M(x), Y(0), M(x), Y(2.60), DW)
    for k in range(3):
        line(M(9500) + k * 1000, Y(0.4), M(9100) + k * 1000, Y(1.9), "A-HATCH")
    arrow(M(9300), Y(1.30), M(8900), Y(1.30), DW, 120)
    text("PG1 SLIDING 3 PANEL", M(8200), Y(2.85), 130, DW, just="mc")
    # deck, kolam (air), filter, bambu, shower
    rect(M(10000), Y(-0.08), M(6500), Y(-0.03), PL)
    rect(M(9600), Y(-0.40), M(7100), Y(-0.15), PL)
    waves(M(9600), Y(-0.40), M(7100), Y(-0.15), PL, 500, 120, 80)
    text("PLUNGE POOL", M(8350), Y(-0.70), 130, AN, just="mc")
    e = rect(M(10000), Y(-0.25), M(6500), Y(2.00), W); dashed(e, "DASHED", 12)
    text("PAGAR BATAS (GARIS PUTUS)", M(8250), Y(2.15), 110, AN, just="mc")
    for k, x in enumerate(range(9620, 9980, 60)):
        line(M(x), Y(-0.03), M(x) + 15, Y(3.0 + (k % 3) * 0.3), PL)
    rect(M(9470), Y(-0.03), M(9430), Y(2.20), F); line(M(9450), Y(2.20), M(9250), Y(2.20), F)
    circle(M(9250), Y(2.12), 70, F); text("OUTDOOR SHOWER", M(9350), Y(2.45), 110, AN, just="mc")
    for y0 in (6590, ):
        pl([(M(7090), Y(-0.03)), (M(7090), Y(0.30)), (M(6590), Y(0.30)), (M(6590), Y(0.75))], F)
    palm(M(6200), Y(-0.25), 3300); bush(M(9900), Y(-0.25), 380, seed=9); bush(M(300), Y(-0.25), 420, seed=10)
    for x in (6800, 9800):
        line(M(x), Y(-0.25), M(x), Y(0.80), "E-POWER-LIGHT"); circle(M(x), Y(0.90), 100, "E-POWER-LIGHT")
    for x in (1000, 5800):
        rect(M(x) - 60, Y(2.10), M(x) + 60, Y(2.45), "E-POWER-LIGHT")
    flags(X0 + 10700, [(-0.25, "-0.25"), (-0.03, "-0.03"), (0, "%%p0.00"), (3.90, "+3.90"), (4.50, "+4.50")])
    zone_title(X0, -14500, "TAMPAK BELAKANG / VIEW POOLSIDE", "SKALA 1:100  |  ZONA 6B  |  DILIHAT DARI UTARA")


if __name__ == "__main__":
    zoom(31500, -15500, 65500, -4500)
    c0 = count()
    zone6a()
    refresh()
    c1 = count()
    zone6b()
    print("tahap6 count", c0, "->", c1, "->", count())
