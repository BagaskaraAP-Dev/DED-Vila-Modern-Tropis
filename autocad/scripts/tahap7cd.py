# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 7C (skema & jadwal kusen) + 7D (tabel rekap struktur & catatan SNI)."""
from ded_lib import *

DW, AN, H = "A-DOOR-WIND", "G-ANNO", "A-HATCH"
FLOOR = -21000.0
ROWS = ["KODE", "DIMENSI", "KUSEN", "DAUN/KACA", "AMBANG", "JUMLAH"]

KUSEN = [
    # kode, cx, w, h, sill, data, tipe
    ("P1", 35700, 1200, 2600, 0, ["P1", "1200x2600", "KAYU MERBAU", "PIVOT SOLID", "%%p0.00", "1 UNIT"], "pivot"),
    ("P2", 37400, 900, 2400, 0, ["P2", "900x2400", "KAYU MERBAU", "PANEL KAYU", "%%p0.00", "2 UNIT"], "swing"),
    ("P3", 39000, 800, 2200, 0, ["P3", "800x2200", "ALUMINIUM", "ACP + KACA", "-0.05", "3 UNIT"], "swing"),
    ("PG1", 41600, 3000, 2600, 0, ["PG1", "3000x2600", "ALUMINIUM", "TEMPERED 10", "%%p0.00", "1 UNIT"], "slide"),
    ("J1", 45000, 2400, 2400, 0, ["J1", "2400x2400", "ALUMINIUM", "LAMINATED 8", "%%p0.00", "2 UNIT"], "curtain"),
    ("BV1", 47700, 600, 450, 2000, ["BV1", "600x450", "ALUMINIUM", "KACA ES 5", "+2.00", "2 UNIT"], "louver"),
]


def kusen(code, cx, w, h, sill, data, kind):
    x1, x2, y1, y2 = cx - w / 2, cx + w / 2, FLOOR + sill, FLOOR + sill + h
    rect(x1, y1, x2, y2, DW); rect(x1 + 50, y1 + (0 if sill == 0 else 50), x2 - 50, y2 - 50, DW)
    ix1, ix2, iy1, iy2 = x1 + 50, x2 - 50, y1 + (0 if sill == 0 else 50), y2 - 50
    if kind == "pivot":
        for e in (line(ix1, iy1, ix2, (iy1 + iy2) / 2, DW), line(ix2, (iy1 + iy2) / 2, ix1, iy2, DW)):
            dashed(e, "DASHED", 6)
        boards(ix1, iy1, ix2, iy2, 100, H, vertical=True)
        rect(ix2 - 150, iy1 + 700, ix2 - 110, iy1 + 1900, DW)
    elif kind == "swing":
        for e in (line(ix1, iy1, ix2, (iy1 + iy2) / 2, DW), line(ix2, (iy1 + iy2) / 2, ix1, iy2, DW)):
            dashed(e, "DASHED", 6)
        if code == "P3":
            rect(ix1 + 100, iy1 + 1300, ix2 - 100, iy2 - 150, DW)
        circle(ix2 - 80, iy1 + 1000, 30, DW)
    elif kind == "slide":
        for k in (1, 2):
            line(x1 + w * k / 3, iy1, x1 + w * k / 3, iy2, DW)
        arrow(x1 + w / 6 - 250, iy1 + 1300, x1 + w / 6 + 250, iy1 + 1300, DW, 120)
        arrow(x2 - w / 6 + 250, iy1 + 1300, x2 - w / 6 - 250, iy1 + 1300, DW, 120)
    elif kind == "curtain":
        line(cx, iy1, cx, iy2, DW); line(ix1, iy1 + 2050, ix2, iy1 + 2050, DW)
        for k in range(3):
            line(ix1 + 200 + k * 250, iy1 + 300, ix1 + 600 + k * 250, iy1 + 1400, H)
    elif kind == "louver":
        y = iy1 + 60
        while y < iy2 - 20:
            line(ix1, y, ix2, y, DW); y += 70
    dimh(x1, x2, y2, y2 + 350)
    dimv(y1, y2, x1, x1 - 350)
    text(code, cx, y2 + 750, 180, DW, just="mc")
    # tabel spesifikasi di bawah kusen
    tw = max(w, 1500)
    ty = FLOOR - 600
    for k, s in enumerate(data):
        rect(cx - tw / 2, ty - (k + 1) * 320, cx + tw / 2, ty - k * 320, AN)
        text(s, cx, ty - k * 320 - 160, 130, AN, just="mc")


def zone7c():
    ty = FLOOR - 600
    for k, s in enumerate(ROWS):
        rect(33500, ty - (k + 1) * 320, 34900, ty - k * 320, AN)
        text(s, 33600, ty - k * 320 - 160, 130, AN, just="ml")
    line(33500, FLOOR, 48700, FLOOR, "A-WALL")
    for args in KUSEN:
        kusen(*args)
    zone_title(33500, -25700, "SKEMA & JADWAL KUSEN PINTU-JENDELA", "SKALA 1:50 (DIGAMBAR 1:1 MODEL)  |  ZONA 7C", 15200)


TABLE = [
    ("KODE", "DIMENSI (mm)", "TUL. UTAMA/ATAS", "TUL. BAWAH/BAGI", "SENGKANG", "MUTU BETON"),
    ("FP1", "1200x1200x300", "D13-150 ATAS", "D13-150 BAWAH", "-", "fc' 25 MPa"),
    ("FP2", "900x900x250", "D13-200 ATAS", "D13-150 BAWAH", "-", "fc' 25 MPa"),
    ("K1", "300x300", "8D16", "-", "%%c10-150", "fc' 25 MPa"),
    ("K2", "150x400", "6D13", "-", "%%c8-150", "fc' 25 MPa"),
    ("KP", "150x150", "4%%c10", "-", "%%c8-200", "fc' 20 MPa"),
    ("SL1", "200x350", "3D13", "3D13", "%%c8-150", "fc' 25 MPa"),
    ("SL2", "150x250", "2D13", "2D13", "%%c8-200", "fc' 25 MPa"),
    ("B1", "250x450", "4D16 / 2D16", "2D16 / 4D16", "%%c10-100/150", "fc' 25 MPa"),
    ("B2", "200x350", "3D13", "3D13", "%%c8-150", "fc' 25 MPa"),
    ("RB1", "150x250", "2D13", "2D13", "%%c8-200", "fc' 25 MPa"),
    ("BK1", "200x400", "4D16", "2D13", "%%c10-100", "fc' 25 MPa"),
    ("RW1", "t=200", "D13-150 GANDA", "D13-150 GANDA", "-", "fc' 25 MPa + WP"),
    ("PELAT DAK", "t=120", "%%c10-150", "%%c10-150", "-", "fc' 25 MPa + WP"),
]
COLW = [1300, 2000, 2400, 2400, 1900, 2000]

NOTES = ("CATATAN STANDAR KONSTRUKSI\\P"
         "1. Beton struktural fc' = 25 MPa (K-300); kolam & dak pakai integral waterproofing.\\P"
         "2. Baja tulangan ulir BJTS 420B, tulangan polos BJTP 280.\\P"
         "3. Selimut beton: 40 mm (udara), 75 mm (kontak tanah).\\P"
         "4. Standar acuan: SNI 2847:2019 (beton) dan SNI 1726:2019 (gempa).\\P"
         "5. Kait sengkang 135%%d, panjang kait 6d (min. 75 mm).")


def zone7d():
    x0, y0, rh = 52500, -17000, 330
    for r, row_ in enumerate(TABLE):
        x = x0
        for c, s in enumerate(row_):
            rect(x, y0 - (r + 1) * rh, x + COLW[c], y0 - r * rh, AN)
            text(s, x + COLW[c] / 2, y0 - r * rh - rh / 2, 140 if r == 0 else 130, AN, just="mc")
            x += COLW[c]
    rect(x0, y0 - rh, x0 + sum(COLW), y0, AN)
    mtext(NOTES, x0, y0 - len(TABLE) * rh - 400, sum(COLW), 140)
    zone_title(x0, -25700, "TABEL REKAPITULASI STRUKTUR & CATATAN SNI", "TANPA SKALA  |  ZONA 7D", 12000)


if __name__ == "__main__":
    zoom(32000, -26500, 66000, -16000)
    c0 = count()
    zone7c()
    refresh()
    c1 = count()
    zone7d()
    print("tahap7cd count", c0, "->", c1, "->", count())
