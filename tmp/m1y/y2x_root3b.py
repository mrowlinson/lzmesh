#!/usr/bin/env python3
"""m1y y2x_root3b: cascade-rejoin scan + next-root triage on fixed input."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m1y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
fx = bytearray(d)
for k in range(3, 5):
    fx[1193+k] = fx[1263+k]
fxd = bytes(fx)
fot, _ = mb_takes(enc(OP, fxd)); fpt, _ = mb_takes(enc(PB, fxd))

# find rejoin: first i>=222, j>=222 with identical (M,run,ml,d)
pidx = {}
for j, t in enumerate(fpt):
    pidx.setdefault(t[:4], []).append(j)
for i in range(221, len(fot)):
    if fot[i][:4] in pidx:
        js = [j for j in pidx[fot[i][:4]] if j >= 221]
        if js:
            print(f"rejoin: o#{i} == p#{js[0]} = {fot[i][:4]}")
            break

# next div AFTER rejoin: walk aligned pairs past rejoin point
# simpler: report span coverage — find first M where takes differ in shape again
om = {t[0]: t[:4] for t in fot}
pm = {t[0]: t[:4] for t in fpt}
qs = sorted(set(om) | set(pm))
print("M-window 1925..2100 both sides:")
for M in qs:
    if 1925 <= M <= 2100:
        o = om.get(M); p = pm.get(M)
        flag = '' if o == p else '   DIV'
        print(f"  M={M} o={o} p={p}{flag}")
