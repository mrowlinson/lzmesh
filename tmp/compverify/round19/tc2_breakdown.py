#!/usr/bin/env python3
"""R19: TC2 flip-matrix breakdown (live x R, e05, patt A/B size or RAW)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rig import *
A, B, X, Y, P = 0x41, 0x42, 0x58, 0x59, 0x50
def trail(patt, r):
    return bytes([0x60 + i for i in range(r)]) if patt == "A" else bytes([0x6F - i for i in range(r)])
LIVES = {"L1": R(A,30)+R(X,2)+R(B,12), "L2": R(A,20)+R(X,2)+R(B,20),
         "L3": R(P,1)+R(A,30)+R(X,2)+R(B,30), "L4": R(X,2)+R(A,30)+R(Y,2)+R(B,30)}
for ln, live in LIVES.items():
    rowA, rowB = [], []
    for r in range(1, 10):
        for patt, row in (("A", rowA), ("B", rowB)):
            data = live + trail(patt, r)
            rc, out, _ = enc(data, "e05")
            assert rc == 0
            row.append("%dC" % len(out) if out[0] == 1 else "R")
    print(ln, "A:", " ".join(rowA))
    print(ln, "B:", " ".join(rowB))
