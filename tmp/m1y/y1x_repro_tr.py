#!/usr/bin/env python3
"""m1y y1x: repro base s07-n4095 e09 + TR L-sweep cross-check (S-side + Q-side)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m1y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
ob, bb = enc(OP, d), enc(PB, d)
ot, _ = mb_takes(ob); bt, _ = mb_takes(bb)
print(f"olen={len(ob)} blen={len(bb)} osha={sha(ob)} bsha={sha(bb)}")
print(f"nt o/b={len(ot)}/{len(bt)} ndiv={ndivs(ot,bt)} fd={firstdivs(ot,bt)}")
print("o#115:", ot[115] if len(ot) > 115 else None)
print("b#115:", bt[115] if len(bt) > 115 else None)

Q, S = 1263, 1193
print(f"base lcp(S,Q)={lcp_at(d,S,Q)} atlas1263={atlas(d,Q)[:4]}")

for L in (4, 5, 6, 8):
    dd = bytearray(d)
    for k in range(3, L):
        dd[S+k] = dd[Q+k]
    dx = bytes(dd)
    oo, pp = enc(OP, dx), enc(PB, dx)
    ott, _ = mb_takes(oo); btt, _ = mb_takes(pp)
    print(f"S-side L={L} lcp={lcp_at(dx,S,Q)}: o@1263={has_take(ott,Q)} olen={len(oo)} | "
          f"b@1263={has_take(btt,Q)} b-from1193={takes_from_S(btt,S)[:3]} blen={len(pp)}")

dd = bytearray(d)
for k in range(3, 8):
    dd[Q+k] = dd[S+k]
dx = bytes(dd)
oo, pp = enc(OP, dx), enc(PB, dx)
ott, _ = mb_takes(oo); btt, _ = mb_takes(pp)
print(f"Q-side L=8 lcp={lcp_at(dx,S,Q)}: o@1263={has_take(ott,Q)} | b@1263={has_take(btt,Q)}")

# generality probe: TR sweep at Q346 (oQ of #15 duel, same cell)
Q2, S2 = 346, 269
print(f"Q346 base lcp={lcp_at(d,S2,Q2)} atlas346={atlas(d,Q2)[:4]} o@346={has_take(ot,Q2)} b@346={has_take(bt,Q2)}")
for L in (4, 5, 6, 8):
    dd = bytearray(d)
    for k in range(3, L):
        dd[S2+k] = dd[Q2+k]
    dx = bytes(dd)
    oo, pp = enc(OP, dx), enc(PB, dx)
    ott, _ = mb_takes(oo); btt, _ = mb_takes(pp)
    print(f"Q346 S-side L={L}: o@346={has_take(ott,Q2)} b@346={has_take(btt,Q2)}")
