# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 8: bingkai master sheet A0 extended, kop gambar vertikal, legenda, skala batang."""
from ded_lib import *

BD, AN = "G-BORDER", "G-ANNO"
X1, Y1, X2, Y2 = -4000, -27000, 76500, 18500
KX1, KX2 = 67500, 75500

LEGEND = [
    ("A-GRID", "Garis as & bubble grid"), ("A-WALL", "Dinding bata 150 & parapet"),
    ("A-WALL-FIN", "Batu alam, kisi ulin, kaca shower"), ("A-DOOR-WIND", "Kusen, daun pintu, jendela, tag"),
    ("A-FURN-SAN", "Furnitur & saniter"), ("A-POOL-LAND", "Kolam, deck, lanskap"),
    ("A-ROOF", "Dak, skylight, kanopi, roof drain"), ("A-HATCH", "Arsir arsitektur"),
    ("S-FOUND", "Pondasi FP, batu kali, RW1"), ("S-COL-BEAM", "Kolom, sloof, balok, pelat"),
    ("S-REBAR", "Tulangan & sengkang"), ("S-HATCH", "Arsir tanah & beton terpotong"),
    ("M-PLUMB", "Pipa air bersih/kotor/limbah"), ("E-POWER-LIGHT", "Lampu, saklar, stop kontak, AC"),
    ("G-DIM", "Dimensi"), ("G-ANNO", "Teks, elevasi, potongan, judul"), ("G-BORDER", "Bingkai & kop gambar"),
]


def frame():
    rect(X1, Y1, X2, Y2, BD); rect(X1 + 500, Y1 + 500, X2 - 500, Y2 - 500, BD)
    dx = (X2 - X1) / 8
    for k in range(8):
        if k:
            line(X1 + k * dx, Y1, X1 + k * dx, Y1 + 500, BD); line(X1 + k * dx, Y2 - 500, X1 + k * dx, Y2, BD)
        cx = X1 + (k + 0.5) * dx
        text(str(k + 1), cx, Y2 - 250, 240, BD, just="mc"); text(str(k + 1), cx, Y1 + 250, 240, BD, just="mc")
    dy = (Y2 - Y1) / 6
    for k in range(6):
        if k:
            line(X1, Y2 - k * dy, X1 + 500, Y2 - k * dy, BD); line(X2 - 500, Y2 - k * dy, X2, Y2 - k * dy, BD)
        cy = Y2 - (k + 0.5) * dy
        lab = "ABCDEF"[k]
        text(lab, X1 + 250, cy, 240, BD, just="mc"); text(lab, X2 - 250, cy, 240, BD, just="mc")


def scale_bar(x0=17500, y0=16900):
    """Skala batang panjang asli (model 1:1, mm): 0-1-2-5-10 m."""
    marks = [0, 1000, 2000, 5000, 10000]
    for k, (a, b) in enumerate(zip(marks, marks[1:])):
        rect(x0 + a, y0, x0 + b, y0 + 200, BD)
        if k % 2 == 0:
            hatch(x0 + a, y0, x0 + b, y0 + 200, 40, BD, 0)
    for m, lab in zip(marks, ("0", "1m", "2m", "5m", "10m")):
        text(lab, x0 + m, y0 + 420, 170, BD, just="mc")
    text("SKALA BATANG (MODEL 1:1 mm, CETAK 1:100)", x0, y0 - 380, 150, BD)


def kop():
    rect(KX1, -26000, KX2, 17500, BD)
    rows = [17500, 13500, 9500, 3500, -11500, -15000, -21500, -26000]
    for y in rows[1:-1]:
        line(KX1, y, KX2, y, BD)
    lab = ["KONSULTAN PERENCANA", "PROYEK", "KEY PLAN & ORIENTASI", "LEGENDA LAYER & SIMBOL",
           "RIWAYAT REVISI", "PENGESAHAN", "DATA LEMBAR"]
    for y, s in zip(rows[:-1], lab):
        text(s, KX1 + 150, y - 280, 130, BD)
    # 1. logo geometris + konsultan
    lx, ly = 68000, 14000
    rect(lx, ly, lx + 2400, ly + 2400, BD)
    pl([(lx + 1200, ly + 150), (lx + 2250, ly + 1200), (lx + 1200, ly + 2250), (lx + 150, ly + 1200)], BD, True)
    circle(lx + 1200, ly + 1200, 650, BD)
    pl([(lx + 1200, ly + 1750), (lx + 700, ly + 850), (lx + 1700, ly + 850)], BD, True)
    text("BAGASKARA A. P.", 70700, 16000, 330, BD)
    text("STUDIO PERENCANA", 70700, 15450, 220, BD)
    text("ARSITEKTUR - STRUKTUR - MEP", 70700, 15000, 150, BD)
    text("Palembang, Indonesia", 70700, 14600, 130, BD)
    # 2. judul proyek
    mtext("DED VILA MODERN\\PTROPIS MINIMALIS\\P1 LANTAI\\P(KAVLING 10m x 14m)", KX1 + 200, 13000, 7600, 420, BD)
    text("Arsitektur + Struktur + Atap + MEP", KX1 + 200, 9800, 220, BD)
    # 3. key plan mini + kompas
    s = 0.2
    kx, ky = 68300, 4300
    rect(kx, ky, kx + 10000 * s, ky + 14000 * s, BD)
    pl([(kx, ky + 4000 * s), (kx + 10000 * s, ky + 4000 * s), (kx + 10000 * s, ky + 8000 * s),
        (kx + 6500 * s, ky + 8000 * s), (kx + 6500 * s, ky + 14000 * s), (kx, ky + 14000 * s)], BD, True)
    hatch(kx, ky + 4000 * s, kx + 6500 * s, ky + 14000 * s, 120, BD, 45)
    hatch(kx + 6500 * s, ky + 4000 * s, kx + 10000 * s, ky + 8000 * s, 120, BD, 45)
    rect(kx + 7100 * s, ky + 8600 * s, kx + 9600 * s, ky + 13600 * s, "A-POOL-LAND")
    text("JALAN", kx + 1000, ky - 300, 150, BD, just="mc")
    text("KAVLING 10 x 14 m", kx, ky + 14000 * s + 200, 140, BD)
    cx, cy = 72900, 7300
    circle(cx, cy, 900, BD)
    pl([(cx, cy + 1100), (cx - 350, cy - 650), (cx, cy - 300), (cx + 350, cy - 650)], BD, True)
    text("U", cx, cy + 1400, 280, BD, just="mc")
    text("SKALA BATANG: DI ATAS ZONA 2", 71000, 4300, 130, BD)
    # 4. legenda 17 layer + simbol
    y = 2600
    for name, desc in LEGEND:
        line(KX1 + 200, y, KX1 + 1400, y, name)
        text(name, KX1 + 1600, y - 65, 130, AN)
        text(desc, KX1 + 3500, y - 55, 110, AN)
        y -= 560
    y -= 150
    sym = [("pipe", 'Pipa air bersih PVC AW %%c3/4"'), ("dash", 'Pipa air kotor PVC AW %%c3"'),
           ("lamp", "Lampu downlight LED"), ("sec", "Tanda potongan A-A / B-B"), ("elev", "Bendera elevasi")]
    for kind, desc in sym:
        if kind == "pipe":
            line(KX1 + 200, y, KX1 + 1400, y, "M-PLUMB")
        elif kind == "dash":
            dashed(line(KX1 + 200, y, KX1 + 1400, y, "M-PLUMB"), "DASHED", 10)
        elif kind == "lamp":
            circle(KX1 + 800, y, 110, "E-POWER-LIGHT")
            line(KX1 + 722, y - 78, KX1 + 878, y + 78, "E-POWER-LIGHT")
            line(KX1 + 722, y + 78, KX1 + 878, y - 78, "E-POWER-LIGHT")
        elif kind == "sec":
            circle(KX1 + 800, y, 220, AN); text("A", KX1 + 800, y, 180, AN, just="mc")
        else:
            pl([(KX1 + 800, y - 100), (KX1 + 690, y + 60), (KX1 + 910, y + 60)], AN, True)
            line(KX1 + 800, y - 100, KX1 + 1400, y - 100, AN)
        text(desc, KX1 + 1600, y - 65, 130, AN)
        y -= 620
    # 5. revisi
    cols = [KX1, KX1 + 1000, KX1 + 2600, KX1 + 6800, KX2]
    heads = ["REV", "TANGGAL", "KETERANGAN", "OLEH"]
    r0 = -12000
    for r in range(4):
        for c in range(4):
            rect(cols[c], r0 - (r + 1) * 600, cols[c + 1], r0 - r * 600, BD)
    for c, h in enumerate(heads):
        text(h, (cols[c] + cols[c + 1]) / 2, r0 - 300, 130, BD, just="mc")
    for c, v in enumerate(["00", "21-12-2026", "ISSUED FOR CONSTRUCTION / DED", "BAP"]):
        text(v, (cols[c] + cols[c + 1]) / 2, r0 - 900, 120, BD, just="mc")
    # 6. pengesahan 2x2
    roles = ["PRINCIPAL ARCHITECT", "STRUCTURAL ENGINEER", "MEP ENGINEER", "PROJECT OWNER"]
    for k, role in enumerate(roles):
        bx = KX1 + (k % 2) * 4000
        by = -15600 - (k // 2) * 2950
        rect(bx + 100, by - 2800, bx + 3900, by, BD)
        text(role, bx + 2000, by - 300, 130, BD, just="mc")
        line(bx + 500, by - 2100, bx + 3500, by - 2100, BD)
        text("( ........................ )", bx + 2000, by - 2450, 120, BD, just="mc")
    # 7. data lembar
    info = ["KODE LEMBAR : DED-ARS-STR-MEP-01", "SATUAN : MILIMETER (mm)",
            "SKALA : 1:1 (MODEL SPACE) / DETAIL TERTERA", "TANGGAL : 21 DESEMBER 2026",
            "DIGAMBAR : BAGASKARA AMUKTI PALAPA", "(C) 2026 Bagaskara Amukti Palapa"]
    for k, s in enumerate(info):
        text(s, KX1 + 200, -22300 - k * 600, 220 if k == 0 else 160, BD)


if __name__ == "__main__":
    zoom(X1 - 1500, Y1 - 1500, X2 + 1500, Y2 + 1500)
    c0 = count()
    frame()
    scale_bar()
    refresh()
    kop()
    refresh()
    print("tahap8 count", c0, "->", count())
