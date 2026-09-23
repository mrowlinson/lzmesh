#!/usr/bin/env python3
"""R18: footer-actuals probe for R12CD reconstructions + corrected T cands."""
import sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from rig import enc, dec, runs, parse_comp

X, Y, Z, W, A, B, C = "X", "Y", "Z", "W", "A", "B", "C"
cells = {
    "A1-mine": [(A,12),(X,3),(B,18)],
    "B-mine": [(A,12),(X,5),(B,18)],
    "C-mine": [(A,12),(X,6),(B,18)],
    "LR-mine": [(X,5),(A,12),(B,16)],
    "E-mine": [(A,12),(X,3),(B,300)],
    "VETO-mine": [(A,12),(X,3),(B,16)],
    "T2cand": [(A,20),(B,20),(Y,1),(Z,1)],
    "T4cand": [(A,20),(B,20),(Y,1)],
    "T0cand": [(A,9),(B,9),(C,9),(Y,1)],
}
for name, spec in cells.items():
    data = runs(spec); n = len(data)
    rc, outb = enc(data, "e05")
    if outb[0:1] != b"\x01":
        print(f"{name} n{n} RAW len={len(outb)}"); continue
    p = parse_comp(outb, n)
    rcd, back = dec(outb)
    print(f"{name} n{n} size={len(outb)} modes={p.get('modes',-1):#x} "
          f"tok={p.get('tokc')} len={p.get('lenc')} lit={p.get('litc')} "
          f"dc={p.get('distc')} bo={p.get('bo')} fo={p.get('fo')} "
          f"self={rcd == 0 and back == data}")
