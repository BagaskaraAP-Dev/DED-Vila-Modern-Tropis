# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Zoom ke jendela tertentu: python view.py x1 y1 x2 y2 (koordinat prompt, mm)."""
import sys
from ded_lib import *

if __name__ == "__main__":
    x1, y1, x2, y2 = map(float, sys.argv[1:5])
    zoom(x1, y1, x2, y2)
    refresh()
    print("view", x1, y1, x2, y2)
