#!/usr/bin/env python3
"""m1y y1x_t500b: T500 499-lift characterization (value-indep, neighbors, oracle-side)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m1y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
S, Q = 1193, 1263
shead, qhead = d[S:S+3], d[Q:Q+3]
Q2, S2 = 500, 430
base = bytearray(d)
base[S2:S2+3] = shead
base[Q2:Q2+3] = qhead
t = bytes(base)

ott, _ = mb_takes(enc(OP, t))
print(f"T500 oracle@500={has_take(ott,Q2)} o-from430={takes_from_S(ott,S2)[:2]}")

for pos in (497, 498, 499, 501, 502):
    outs = []
    for v in ko_vals(t, pos):
        dx = bytearray(t); dx[pos] = v
        btt, _ = mb_takes(enc(PB, bytes(dx)))
        h = has_take(btt, Q2, S=S2)
        outs.append(f"{v:#04x}={'T' if h else '.'}")
    print(f"KO@{pos}: {' '.join(outs)}")
