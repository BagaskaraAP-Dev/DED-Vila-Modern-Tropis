# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Hapus hasil Tahap 8 (objek setelah indeks 6525) lalu gambar ulang."""
from ded_lib import *
import tahap8

if __name__ == "__main__":
    print("sebelum", count())
    rollback(6525)
    print("setelah rollback", count())
    zoom(tahap8.X1 - 1500, tahap8.Y1 - 1500, tahap8.X2 + 1500, tahap8.Y2 + 1500)
    tahap8.frame()
    tahap8.scale_bar()
    refresh()
    tahap8.kop()
    refresh()
    print("tahap8 count", 6525, "->", count())
