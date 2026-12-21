# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Screenshot tiap gambar kerja untuk laporan Word.

Tiap gambar di-zoom sendiri, jendela AutoCAD ditangkap (PrintWindow), lalu
dipotong tepat di batas gambarnya. Posisi piksel dihitung dari VIEWCTR,
VIEWSIZE, dan SCREENSIZE; viewport mulai di piksel (1, 229) pada tangkapan.
"""
import os
import subprocess
import time
from PIL import Image
from ded_lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "screenshots", "laporan")
TMP = os.path.join(OUT, "_tmp.png")
VX0, VY0 = 1, 229
PAD = 250

SHEETS = [
    ("z1-denah-arsitektur", -3000, -4800, 14300, 16200),
    ("z2-denah-pondasi", 14500, -4800, 31500, 17600),
    ("z3-denah-atap", 32000, -4800, 49000, 16200),
    ("z4-denah-mep", 49500, -4800, 66500, 16200),
    ("z5a-tampak-depan", -2500, -15300, 13800, -5000),
    ("z5b-potongan-aa", 13800, -15300, 30300, -5000),
    ("z6a-potongan-bb", 30300, -15300, 49800, -5000),
    ("z6b-tampak-belakang", 49800, -15300, 66500, -5000),
    ("z7a-detail-penulangan", -2500, -26400, 16000, -16300),
    ("z7b-detail-fp1-kolam", 16000, -26400, 32500, -16300),
    ("z7c-jadwal-kusen", 32500, -26400, 50500, -16300),
    ("z7d-tabel-struktur", 50500, -26400, 66500, -16300),
]
KOP = [(67300, 3300, 75700, 17700), (67300, -11700, 75700, 3300), (67300, -26200, 75700, -11700)]


def grab(x1, y1, x2, y2):
    zoom(x1 - PAD, y1 - PAD, x2 + PAD, y2 + PAD)
    refresh()
    time.sleep(1.2)
    sw, sh = R(lambda: doc.GetVariable("SCREENSIZE"))
    cx, cy, _ = R(lambda: doc.GetVariable("VIEWCTR"))
    k = sh / R(lambda: doc.GetVariable("VIEWSIZE"))
    subprocess.run(["powershell", "-NoProfile", "-File", os.path.join(HERE, "capture_acad.ps1"), "-Out", TMP],
                   check=True, capture_output=True)
    px = lambda x: VX0 + sw / 2 + (x + OX - cx) * k
    py = lambda y: VY0 + sh / 2 - (y - cy) * k
    box = (round(px(x1 - PAD)), round(py(y2 + PAD)), round(px(x2 + PAD)), round(py(y1 - PAD)))
    with Image.open(TMP) as im:
        return im.convert("RGB").crop(box)


if __name__ == "__main__":
    import ctypes
    ctypes.windll.user32.SetCursorPos(700, 15)  # title bar: crosshair tidak ikut tertangkap
    os.makedirs(OUT, exist_ok=True)
    for name, *b in SHEETS:
        im = grab(*b)
        im.save(os.path.join(OUT, name + ".png"))
        print(name, im.size)
    parts = [grab(*b) for b in KOP]
    gap = 24
    h = max(p.height for p in parts)
    sheet = Image.new("RGB", (sum(p.width for p in parts) + gap * 2, h), (33, 40, 48))
    x = 0
    for p in parts:
        sheet.paste(p, (x, 0)); x += p.width + gap
    sheet.save(os.path.join(OUT, "z8-kop-gambar.png"))
    print("z8-kop-gambar", sheet.size)
    os.remove(TMP)
    zoom(-4800, -27800, 77300, 19300)
    refresh()
