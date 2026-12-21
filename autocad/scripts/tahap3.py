# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 3: denah pembalokan, pelat dak, rencana atap (X0 = 35000)."""
from ded_lib import *
from tahap2 import FP1_PTS, SL1_SEGS

X0 = 35000
CB, RF, AN, SH = "S-COL-BEAM", "A-ROOF", "G-ANNO", "S-HATCH"
B1_SEGS = [(0, 4000, 10000, 4000), (0, 8000, 10000, 8000), (0, 11000, 6500, 11000),
           (0, 14000, 6500, 14000), (0, 4000, 0, 14000), (3500, 4000, 3500, 14000),
           (6500, 4000, 6500, 14000), (10000, 4000, 10000, 8000)]
B2_SEGS = [(0, 6000, 10000, 6000), (4200, 8000, 4200, 14000), (3500, 12500, 6500, 12500)]
RB1_SEGS = [(0, 0, 0, 4000), (10000, 0, 10000, 4000), (10000, 8000, 10000, 14000),
            (6500, 14000, 10000, 14000)]
BK1_X = [150, 3500, 6350]


def sh(segs):
    return [(X0 + a, b, X0 + c, d) for a, b, c, d in segs]


def rd(x, y):
    circle(X0 + x, y, 120, RF); circle(X0 + x, y, 60, RF)
    text('RD %%c3"', X0 + x + 170, y - 60, 130, RF)


if __name__ == "__main__":
    zoom(X0 - 3500, -4500, X0 + 13500, 16800)
    c0 = count()
    plan_grid(X0, "DENAH PEMBALOKAN, PELAT DAK & RENCANA ATAP", "SKALA 1:100  |  ZONA 3")
    refresh()
    # balok: digambar garis putus (berada di bawah pelat)
    for e in walls(sh(B1_SEGS), [], CB, 250.0):
        dashed(e, "DASHED", 12)
    for e in walls(sh(B2_SEGS), [], CB, 200.0):
        dashed(e, "DASHED", 8)
    for e in walls(sh(RB1_SEGS), [], CB, 150.0):
        dashed(e, "DASHED", 6)
    refresh()
    # kolom K1 (garis putus proyeksi)
    for x, y in FP1_PTS:
        rectc(X0 + x, y, 300, 300, CB)
    # kanopi kantilever + BK1
    rect(X0, 1200, X0 + 6500, 4000, RF)
    for x in BK1_X:
        for e in (rect(X0 + x - 100, 1200, X0 + x + 100, 4000, CB),):
            dashed(e, "DASHED", 8)
    hatch(X0, 1200, X0 + 6500, 3925, 400, "A-HATCH", 45)
    text("KANOPI KANTILEVER +3.10", X0 + 3250, 2600, 150, AN, just="mc")
    # parapet keliling t=150, outline bangunan L
    outer = [(-75, 3925), (10075, 3925), (10075, 8075), (6575, 8075), (6575, 14075), (-75, 14075)]
    inner = [(75, 4075), (9925, 4075), (9925, 7925), (6425, 7925), (6425, 13925), (75, 13925)]
    pl([(X0 + x, y) for x, y in outer], "A-WALL", True)
    pl([(X0 + x, y) for x, y in inner], "A-WALL", True)
    # skylight + mullion
    rect(X0 + 4400, 8050, X0 + 6200, 9450, RF); rect(X0 + 4450, 8100, X0 + 6150, 9400, RF)
    for x in (5000, 5600):
        line(X0 + x, 8100, X0 + x, 9400, RF)
    line(X0 + 4450, 8750, X0 + 6150, 8750, RF)
    for k in range(6):
        line(X0 + 4500 + k * 280, 8150, X0 + 4700 + k * 280, 8400, "A-HATCH")
    leader(X0 + 5300, 9000, X0 + 7200, 9900, "SKYLIGHT TEMPERED LAMINATED 1800x1400")
    # roof drain + panah kemiringan 2%
    RD = [(250, 4250), (9750, 4250), (250, 13750), (6250, 13750)]
    for x, y in RD:
        rd(x, y)
    for (sx, sy), (ex, ey) in (((3000, 6000), (600, 4600)), ((7000, 6000), (9400, 4600)),
                               ((2000, 11500), (550, 13400)), ((5300, 11500), (6000, 13400))):
        arrow(X0 + sx, sy, X0 + ex, ey, RF, 220)
        text("SLOPE 2%", X0 + (sx + ex) / 2 + 120, (sy + ey) / 2, 130, RF)
    for x, y in RD:
        e = line(X0 + 3250, 9000, X0 + x, y, "A-HATCH"); dashed(e, "DASHED", 10)
    # area servis outdoor AC + SWH di atas dak KM
    rect(X0 + 4500, 9750, X0 + 6300, 10850, RF)
    for x0 in (4600, 5150):
        rect(X0 + x0, 9850, X0 + x0 + 450, 10150, RF); circle(X0 + x0 + 225, 10000, 110, RF)
    rect(X0 + 5000, 10350, X0 + 6200, 10750, RF); line(X0 + 5000, 10350, X0 + 6200, 10750, RF)
    text("OUTDOOR AC", X0 + 4600, 10250, 110, RF)
    text("SOLAR WATER HEATER", X0 + 5000, 10800, 110, RF)
    # proyeksi kolam di bawah
    e = rect(X0 + 7100, 8600, X0 + 9600, 13600, "A-POOL-LAND"); dashed(e, "HIDDEN", 15)
    text("PROYEKSI PLUNGE POOL (TERBUKA)", X0 + 8350, 11100, 130, AN, rot=90, just="mc")
    # notasi
    text("PELAT DAK BETON t=120, SCREED 2%", X0 + 1750, 9600, 150, AN, just="mc")
    text("PARAPET t=150 +4.50", X0 + 1750, 9250, 130, AN, just="mc")
    leader(X0 + 3500, 7000, X0 + 2300, 7300, "B1 250x450")
    leader(X0 + 7000, 6000, X0 + 7700, 6700, "B2 200x350")
    leader(X0 + 10000, 11000, X0 + 10700, 11700, "RB1 150x250")
    leader(X0 + 6350, 2600, X0 + 7600, 2000, "BK1 200x400")
    print("tahap3 count", c0, "->", count())
