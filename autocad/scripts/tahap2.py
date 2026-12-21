# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 2: denah rencana pondasi, kolom & sloof (X0 = 17500)."""
from ded_lib import *
from tahap1a import WALL_SEGS

X0 = 17500
SF, CB, SH, AN = "S-FOUND", "S-COL-BEAM", "S-HATCH", "G-ANNO"

FP1_PTS = [(0, 4000), (3500, 4000), (6500, 4000), (10000, 4000),
           (0, 8000), (3500, 8000), (6500, 8000), (10000, 8000),
           (0, 11000), (3500, 11000), (6500, 11000),
           (0, 14000), (3500, 14000), (6500, 14000)]
FP2_PTS = [(0, 0), (3500, 0)]
K2_PTS = [(0, 0, 0), (3500, 0, 0), (7000, 4000, 90), (9400, 4000, 90)]
KP_PTS = [(4200, 8000), (4200, 11000), (4200, 12000), (4200, 14000),
          (5200, 9500), (5200, 11000), (6500, 9500), (6500, 12000)]
SL1_SEGS = [(0, 4000, 10000, 4000), (0, 8000, 10000, 8000), (0, 11000, 6500, 11000),
            (0, 14000, 6500, 14000), (0, 0, 0, 14000), (3500, 0, 3500, 14000),
            (6500, 4000, 6500, 14000), (10000, 4000, 10000, 8000), (0, 0, 3500, 0)]
SL2_SEGS = [(4200, 8000, 4200, 14000), (5200, 9500, 5200, 11000),
            (5200, 9500, 6500, 9500), (4200, 12000, 6500, 12000)]
BOUNDARY = [(0, 0, 0, 14000), (10000, 0, 10000, 14000), (0, 14000, 10000, 14000)]


def fix_labels():
    for i in range(count()):
        e = R(lambda: ms.Item(i))
        if R(lambda: e.ObjectName) != "AcDbText":
            continue
        s = R(lambda: e.TextString)
        if s == "& DINING":
            R(lambda: setattr(e, "TextString", "DINING"))
            R(lambda: setattr(e, "TextAlignmentPoint", P(4900, 7650)))
        elif s == "OPEN-PLAN LIVING":
            R(lambda: setattr(e, "TextAlignmentPoint", P(8100, 5350)))
        elif s == "KM 1 (ENSUITE)":
            R(lambda: setattr(e, "TextAlignmentPoint", P(5600, 12750)))


def sh(segs):
    return [(X0 + a, b, X0 + c, d) for a, b, c, d in segs]


def column(cx, cy, w, h, code):
    rectc(cx, cy, w, h, CB)
    hatch(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 45, CB, 45)


if __name__ == "__main__":
    fix_labels()
    zoom(X0 - 3500, -4500, X0 + 13500, 16800)
    c0 = count()
    plan_grid(X0, "DENAH RENCANA PONDASI, KOLOM & SLOOF", "SKALA 1:100  |  ZONA 2")
    refresh()
    # pondasi batu kali menerus: dasar 700 (garis putus) + puncak 300
    for e in walls(sh(WALL_SEGS + BOUNDARY), [], SF, 700.0) or []:
        dashed(e, "HIDDEN", 15)
    walls(sh(WALL_SEGS + BOUNDARY), [], SF, 300.0)
    refresh()
    # sloof
    walls(sh(SL1_SEGS), [], CB, 200.0)
    for e in walls(sh(SL2_SEGS), [], CB, 150.0) or []:
        dashed(e, "DASHED", 10)
    refresh()
    # footplat + lantai kerja + kolom
    for x, y in FP1_PTS:
        rectc(X0 + x, y, 1300, 1300, SF); rectc(X0 + x, y, 1200, 1200, SF)
        column(X0 + x, y, 300, 300, "K1")
    for x, y in FP2_PTS:
        rectc(X0 + x, y, 1000, 1000, SF); rectc(X0 + x, y, 900, 900, SF)
    for x, y, rot in K2_PTS:
        w, h = (150, 400) if rot == 0 else (400, 150)
        column(X0 + x, y, w, h, "K2")
    for x, y in KP_PTS:
        column(X0 + x, y, 150, 150, "KP")
    refresh()
    # struktur kolam RW1 t=200
    rect(X0 + 6900, 8400, X0 + 9800, 13800, SF); rect(X0 + 7100, 8600, X0 + 9600, 13600, SF)
    for a in ((6900, 8400, 7100, 13800), (9600, 8400, 9800, 13800),
              (7100, 8400, 9600, 8600), (7100, 13600, 9600, 13800)):
        hatch(X0 + a[0], a[1], X0 + a[2], a[3], 80, SH, 45)
    text("PLUNGE POOL - LANTAI & DINDING BETON BERTULANG", X0 + 8350, 11300, 130, AN, rot=90, just="mc")
    # callout notasi struktur
    leader(X0 + 3500, 8000, X0 + 2300, 9300, "FP1 1200x1200 + K1 300x300")
    leader(X0 + 3500, 0, X0 + 2200, 1600, "FP2 900x900 + K2 150x400")
    leader(X0 + 7000, 4000, X0 + 7800, 5600, "K2 150x400")
    leader(X0 + 4200, 12000, X0 + 2600, 12700, "KP 150x150")
    leader(X0 + 1750, 4000, X0 + 1000, 5900, "SL1 200x350")
    leader(X0 + 4200, 10000, X0 + 2600, 10300, "SL2 150x250")
    leader(X0 + 9800, 12000, X0 + 10600, 12700, "RW1 t=200")
    leader(X0 + 10000, 2000, X0 + 10700, 2600, "PONDASI BATU KALI 300/700")
    text("FP1 : 14 TITIK  |  FP2 : 2 TITIK  |  KP : 8 TITIK", X0, -4200, 140, AN)
    print("tahap2 count", c0, "->", count())
