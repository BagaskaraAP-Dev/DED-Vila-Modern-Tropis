# Copyright (C) 2026 Bagaskara Amukti Palapa
# SPDX-License-Identifier: MIT
"""Verifikasi akhir: jumlah objek per layer, zoom seluruh lembar, simpan DWG."""
import os
from ded_lib import *
from tahap8 import LEGEND, X1, Y1, X2, Y2

OUT = r"C:\Users\User\Desktop\DED-Vila-AutoCAD\DED-Vila-Modern-Tropis.dwg"


def layer_count(name):
    ssn = "DEDCNT"
    try:
        R(lambda: doc.SelectionSets.Item(ssn).Delete())
    except Exception:
        pass
    ss = typed(R(lambda: doc.SelectionSets.Add(ssn)))
    ft = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_I2, [8])
    fd = win32com.client.VARIANT(pythoncom.VT_ARRAY | pythoncom.VT_VARIANT, [name])
    R(lambda: ss.Select(5, None, None, ft, fd))
    n = R(lambda: ss.Count)
    R(lambda: ss.Delete())
    return n


if __name__ == "__main__":
    total = 0
    for name, _ in LEGEND + [("0", "")]:
        n = layer_count(name)
        total += n
        print(f"{name:15s} {n}")
    print("TOTAL", total, "modelspace", count())
    zoom(X1 - 800, Y1 - 800, X2 + 800, Y2 + 800)
    refresh()
    if not os.path.exists(OUT):
        R(lambda: doc.SaveAs(OUT))
        print("disimpan", OUT)
    else:
        print("file sudah ada, tidak ditimpa:", OUT)
