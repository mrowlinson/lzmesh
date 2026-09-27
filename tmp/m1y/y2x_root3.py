#!/usr/bin/env python3
"""m1y y2x_root3: takes window at fixed-input #221 + root3 triage (atlas/KO/lift)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m1y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
fx = bytearray(d)
for k in range(3, 5):
    fx[1193+k] = fx[1263+k]
fxd = bytes(fx)
fot, _ = mb_takes(enc(OP, fxd)); fpt, _ = mb_takes(enc(PB, fxd))
for i in range(218, 230):
    o = fot[i][:4] if i < len(fot) else None
    p = fpt[i][:4] if i < len(fpt) else None
    print(f"#{i} o={o} p={p} {'DIV' if o != p else ''}")

# root3 = first div at/after #221: identify Q + direction
i = 221
oM, orun, oml, od = fot[i][:4]
pM, prun, pml, pd = fpt[i][:4]
print(f"root3: o#221={fot[i][:4]} p#221={fpt[i][:4]}")
# underfire or overfire? check port take at oM / oracle take at pM on FIXED input
print("atlas oM:", atlas(fxd, oM)[:4])
print("atlas pM:", atlas(fxd, pM)[:4])
