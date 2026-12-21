# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Ringkas label 7A lewat selection set berfilter (wildcard), lalu laporkan."""
from ded_lib import *

FIX = [("*TUMPUAN 250x450", "B1 TUMPUAN"), ("*LAPANGAN 250x450", "B1 LAPANGAN"),
       ("ATAS 4D16 / BAWAH 2D16", "ATAS 4D16, BWH 2D16"), ("ATAS 2D16 / BAWAH 4D16", "ATAS 2D16, BWH 4D16"),
       ("ATAS 3D13 / BAWAH 3D13", "ATAS & BWH 3D13")]


def select_text(pattern):
    name = "DEDFIX"
    try:
        R(lambda: doc.SelectionSets.Item(name).Delete())
    except Exception:
        pass
    ss = R(lambda: doc.SelectionSets.Add(name))
    ft = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_I2, [0, 1])
    fd = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_VARIANT, ["TEXT", pattern])
    R(lambda: ss.Select(5, None, None, ft, fd))
    return ss, [R(lambda: ss.Item(i)) for i in range(R(lambda: ss.Count))]


if __name__ == "__main__":
    ss, allb1 = select_text("B1*")
    print("teks B1*:", [R(lambda: e.TextString) for e in allb1])
    R(lambda: ss.Delete())
    n = 0
    for pat, new in FIX:
        ss, ents = select_text(pat)
        for e in ents:
            setp(e, "TextString", new); n += 1
        R(lambda: ss.Delete())
    print("fixed", n)
