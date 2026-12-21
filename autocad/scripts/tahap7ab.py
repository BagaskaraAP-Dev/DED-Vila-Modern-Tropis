# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Tahap 7A (penulangan kolom, balok, sloof, skala 5:1) + 7B (FP1 & dinding kolam, skala 3:1)."""
from ded_lib import *

CB, RB, SH, AN, SF, PL = "S-COL-BEAM", "S-REBAR", "S-HATCH", "G-ANNO", "S-FOUND", "A-POOL-LAND"


def bar(x, y, d_units):
    circle(x, y, d_units / 2, RB); circle(x, y, d_units / 4, RB)


def section(x0, y0, b, h, sc, cover, sd, bars, notes, hook=True, ties=False):
    """Penampang beton bertulang. bars: [(x_mm, y_mm, d_mm)] relatif sudut kiri bawah."""
    W, H = b * sc, h * sc
    rect(x0, y0, x0 + W, y0 + H, CB)
    hatch(x0, y0, x0 + W, y0 + H, 260, SH, 45)
    c, t = cover * sc, sd * sc
    rect(x0 + c, y0 + c, x0 + W - c, y0 + H - c, RB)
    rect(x0 + c + t, y0 + c + t, x0 + W - c - t, y0 + H - c - t, RB)
    if hook:  # kait gempa 135 derajat di sudut kiri atas
        hx, hy = x0 + c + t, y0 + H - c - t
        L = max(6 * sd, 75) * sc * 0.7
        for o in (0, t):
            line(hx + o, hy, hx + o + L * 0.707, hy - L * 0.707, RB)
            line(hx, hy - o, hx + L * 0.707, hy - o - L * 0.707, RB)
    if ties:  # crosstie Ø8 dua arah
        for o in (-20, 20):
            line(x0 + c + t, y0 + H / 2 + o, x0 + W - c - t, y0 + H / 2 + o, RB)
            line(x0 + W / 2 + o, y0 + c + t, x0 + W / 2 + o, y0 + H - c - t, RB)
    for bx, by, d in bars:
        bar(x0 + bx * sc, y0 + by * sc, d * sc)
    dimh(x0, x0 + W, y0 + H, y0 + H + 350, txt=str(b))
    dimv(y0, y0 + H, x0, x0 - 350, txt=str(h))
    cx = x0 + W / 2
    for k, s in enumerate(notes):
        text(s, cx, y0 - 450 - k * 230, 160 if k == 0 else 130, AN, just="mc")


def row(n, x1, x2):
    if n == 1:
        return [(x1 + x2) / 2]
    return [x1 + (x2 - x1) * k / (n - 1) for k in range(n)]


def zone7a():
    sc, base = 5, -21300
    # K1 300x300, 8D16, Ø10-150, crosstie Ø8
    o = 40 + 10 + 8
    k1 = [(x, y, 16) for x in (o, 150, 300 - o) for y in (o, 150, 300 - o) if not (x == 150 and y == 150)]
    section(0, base, 300, 300, sc, 40, 10, k1,
            ["K1 300x300", "TUL. UTAMA 8D16", "SENGKANG %%c10-150", "CROSSTIE %%c8", "SELIMUT 40"], ties=True)
    # K2 150x400, 6D13, Ø8-150
    o = 40 + 8 + 6.5
    k2 = [(x, y, 13) for x in (o, 150 - o) for y in (o, 200, 400 - o)]
    section(2900, base, 150, 400, sc, 40, 8, k2, ["K2 150x400", "TUL. 6D13", "SENGKANG %%c8-150"])
    # KP 150x150, 4Ø10, Ø8-200
    o = 25 + 8 + 5
    kp = [(x, y, 10) for x in (o, 150 - o) for y in (o, 150 - o)]
    section(5100, base, 150, 150, sc, 25, 8, kp, ["KP 150x150", "TUL. 4%%c10", "SENGKANG %%c8-200"])
    # B1 250x450 tumpuan & lapangan
    o = 40 + 10 + 8
    w = 40 + 10 + 5
    def b1(top, bot):
        return ([(x, 450 - o, 16) for x in row(top, o, 250 - o)] + [(x, o, 16) for x in row(bot, o, 250 - o)]
                + [(w, 225, 10), (250 - w, 225, 10)])
    section(7300, base, 250, 450, sc, 40, 10, b1(4, 2),
            ["B1 TUMPUAN 250x450", "ATAS 4D16 / BAWAH 2D16", "PINGGANG 2D10", "SENGKANG %%c10-100"])
    section(10000, base, 250, 450, sc, 40, 10, b1(2, 4),
            ["B1 LAPANGAN 250x450", "ATAS 2D16 / BAWAH 4D16", "PINGGANG 2D10", "SENGKANG %%c10-150"])
    # SL1 200x350, 3D13 atas & bawah, Ø8-150
    o = 40 + 8 + 6.5
    sl = [(x, 350 - o, 13) for x in row(3, o, 200 - o)] + [(x, o, 13) for x in row(3, o, 200 - o)]
    section(12900, base, 200, 350, sc, 40, 8, sl, ["SL1 200x350", "ATAS 3D13 / BAWAH 3D13", "SENGKANG %%c8-150"])
    leader(750 + 290, base + 1500 - 290, 1900, base + 2200, "KAIT GEMPA 135%%d", AN)
    zone_title(0, -25700, "DETAIL PENULANGAN KOLOM, BALOK & SLOOF", "SKALA DETAIL 5:1  |  ZONA 7A", 15500)


def zone7b():
    sc = 3
    cx = 20000
    yb = -23000  # dasar pelat footplat (-1.60)
    # pasir urug 100, lantai kerja 50, pelat 1200 x 300, pedestal 300, sloof 200x350
    rect(cx - 1950, yb - 450, cx + 1950, yb - 150, SH); hatch(cx - 1950, yb - 450, cx + 1950, yb - 150, 90, SH, 135)
    rect(cx - 1950, yb - 150, cx + 1950, yb, SF); hatch(cx - 1950, yb - 150, cx + 1950, yb, 60, SH, 45)
    rect(cx - 1800, yb, cx + 1800, yb + 900, CB); hatch(cx - 1800, yb, cx + 1800, yb + 900, 300, SH, 45)
    ytop_ped = yb + 900 + 950 * sc
    rect(cx - 450, yb + 900, cx + 450, ytop_ped, CB)
    rect(cx - 300, ytop_ped, cx + 300, ytop_ped + 1050, CB)
    hatch(cx - 300, ytop_ped, cx + 300, ytop_ped + 1050, 200, SH, 45)
    gnd = ytop_ped + 1050 - 250 * sc
    line(cx - 2500, gnd, cx + 2600, gnd, SF)
    for a in ((cx - 2500, yb - 450, cx - 1950, gnd - 50), (cx + 1950, yb - 450, cx + 2600, gnd - 50),
              (cx - 1800, yb + 950, cx - 500, gnd - 50), (cx + 500, yb + 950, cx + 1800, gnd - 50)):
        soil(*a, SH, 300)
    # jaring D13-150 bawah & atas
    for y, up in ((yb + 225, 1), (yb + 900 - 225, -1)):
        pl([(cx - 1575, y + up * 400), (cx - 1575, y), (cx + 1575, y), (cx + 1575, y + up * 400)], RB)
        x = cx - 1575 + 225
        while x < cx + 1575:
            bar(x, y + up * 30, 39); x += 450
    # stek 8D16 tekuk L=350
    for x, side in ((cx - 300, -1), (cx + 300, 1)):
        pl([(x + side * 1050, yb + 300), (x, yb + 300), (x, ytop_ped + 900)], RB)
    line(cx, yb + 300, cx, ytop_ped + 900, RB)
    y = yb + 1100
    while y < ytop_ped - 100:
        line(cx - 330, y, cx + 330, y, RB); y += 450
    rect(cx - 180, ytop_ped + 120, cx + 180, ytop_ped + 930, RB)
    for x in (cx - 135, cx, cx + 135):
        bar(x, ytop_ped + 165, 39); bar(x, ytop_ped + 885, 39)
    lx = cx + 2700
    leader(cx + 1000, yb + 600, lx, yb + 1300, "FP1 1200x1200 t=300", AN)
    leader(cx + 1200, yb + 225, lx, yb + 700, "D13-150 BAWAH", AN)
    leader(cx + 1300, yb + 675, lx, yb + 1900, "D13-150 ATAS", AN)
    leader(cx + 900, yb + 300, lx, yb + 100, "STEK 8D16 L=350", AN)
    leader(cx + 1700, yb - 75, lx, yb - 450, "LANTAI KERJA 50", AN)
    leader(cx + 1700, yb - 300, lx, yb - 900, "PASIR URUG 100", AN)
    leader(cx + 300, ytop_ped + 600, lx, ytop_ped + 1350, "SLOOF SL1 200x350", AN)
    leader(cx + 2300, gnd, lx, gnd + 150, "MUKA TANAH ASLI -0.25", AN)
    dimh(cx - 1800, cx + 1800, yb, yb - 800, txt="1200")
    dimv(yb, yb + 900, cx - 1800, cx - 2200, txt="300")

    # --- dinding & gutter kolam RW1 (skala 3)
    wx1, wx2 = 26250, 26850
    fb, ft = -23000, -22400          # pelat dasar 200
    deck = ft + 1370 * sc            # -0.03
    water = ft + 1250 * sc           # -0.15
    pl([(wx1, fb), (30500, fb), (30500, ft), (wx2, ft), (wx2, deck), (wx1, deck)], CB, True)
    hatch(wx1, fb, wx2, deck, 260, SH, 45); hatch(wx2, fb, 30500, ft, 260, SH, 45)
    rect(26100, fb - 150, 30500, fb, SF)
    pl([(30400, fb - 200), (30600, fb + 200), (30400, ft - 100), (30600, ft + 300)], AN)
    # tulangan ganda D13-150
    for x in (wx1 + 120, wx2 - 120):
        line(x, fb + 120, x, deck - 120, RB)
        y = fb + 300
        while y < deck - 150:
            bar(x + (40 if x < 26500 else -40), y, 39); y += 450
    for y in (fb + 120, ft - 120):
        line(wx1 + 120, y, 30400, y, RB)
        x = wx1 + 450
        while x < 30400:
            bar(x, y + (40 if y < -22700 else -40), 39); x += 450
    # waterstop PVC, waterproofing + mozaik, batu bibir andesit
    rect(26530, ft - 225, 26570, ft + 225, RB); circle(26550, ft - 245, 20, RB); circle(26550, ft + 245, 20, RB)
    pl([(wx2 + 30, deck - 100), (wx2 + 30, ft + 30), (30400, ft + 30)], PL)
    pl([(wx2 + 60, deck - 100), (wx2 + 60, ft + 60), (30400, ft + 60)], PL)
    y = ft + 60
    while y < deck - 150:
        line(wx2 + 30, y, wx2 + 60, y, PL); y += 75
    rect(wx1 - 50, deck, wx2 + 120, deck + 90, PL); hatch(wx1 - 50, deck, wx2 + 120, deck + 90, 45, "A-HATCH", 30)
    line(wx2, water, 30400, water, PL)
    waves(wx2 + 100, water - 500, 30400, water - 60, PL, 700, 220, 90)
    # gutter overflow + grill + pipa ke balancing tank
    gb = deck - 750
    pl([(25450, deck), (25450, gb - 100), (wx1, gb - 100), (wx1, gb), (25550, gb), (25550, deck)], CB, True)
    rect(25550, deck - 30, wx1, deck, PL)
    for x in range(25600, wx1, 80):
        line(x, deck - 30, x, deck, PL)
    line(25850, gb - 100, 25850, -21500, "M-PLUMB"); line(25950, gb - 100, 25950, -21500, "M-PLUMB")
    text('PIPA %%c3" KE BALANCING TANK', 26080, -21400, 120, "M-PLUMB", rot=90)
    rect(25000, deck - 60, 25450, deck, PL); boards(25000, deck - 60, 25450, deck, 150, "A-HATCH", vertical=True)
    soil(25000, -23300, 25450, deck - 100, SH, 300)
    lx = 27600
    leader(wx1 + 300, -21000, lx, -20800, "RW1 t=200, D13-150 GANDA", AN)
    leader(26550, ft, lx, -21900, "PVC WATERSTOP", AN)
    leader(wx2 + 45, -20200, lx, -20200, "WATERPROOFING + MOZAIK", AN)
    leader(wx2 + 60, deck + 45, lx, -18900 + 450, "BATU BIBIR ANDESIT", AN)
    leader(25900, deck - 15, lx, deck + 650, "GUTTER OVERFLOW + GRILL", AN)
    leader(29000, ft - 300, 29300, -23600, "PELAT DASAR t=200", AN)
    dimv(ft, deck, wx1, 24800, txt="1370")
    zone_title(17500, -25700, "DETAIL FOOTPLAT FP1 & WATERPROOFING KOLAM", "SKALA DETAIL 3:1  |  ZONA 7B", 14000)


if __name__ == "__main__":
    zoom(-1500, -26500, 32500, -16000)
    c0 = count()
    zone7a()
    refresh()
    c1 = count()
    zone7b()
    print("tahap7ab count", c0, "->", c1, "->", count())
