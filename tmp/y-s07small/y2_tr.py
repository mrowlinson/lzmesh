#!/usr/bin/env python3
"""y2: TR probes — extend lcp(1193,1263) 3->L; does port take? (finder-visibility split)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
Q, S = 1263, 1193
print(f"base lcp={lcp_at(d,S,Q)}; Qctx={d[Q:Q+10].hex()} Sctx={d[S:S+10].hex()}")

# takes covering the S-side edit zone [1196,1201) — disturbance check
ob, bb = enc(OP, d), enc(PB, d)
ot, _ = mb_takes(ob); bt, _ = mb_takes(bb)
print("o takes M in [1180,1210]:", [(M,run,ml,dd) for (M,run,ml,dd,i,s,b) in ot if 1180<=M<=1210])
print("b takes M in [1180,1210]:", [(M,run,ml,dd) for (M,run,ml,dd,i,s,b) in bt if 1180<=M<=1210])

# TR-S-side: force d[S:S+L]==d[Q:Q+L] for L=4..8 (Q bytes intact)
for L in (4, 5, 6, 8):
    dd = bytearray(d)
    for k in range(3, L):
        dd[S+k] = dd[Q+k]
    ddx = bytes(dd)
    lcp = lcp_at(ddx, S, Q)
    oo, pp = enc(OP, ddx), enc(PB, ddx)
    ott, _ = mb_takes(oo); btt, _ = mb_takes(pp)
    print(f"L={L} lcp={lcp}: o-take@1263={has_take(ott,Q)} o-from1193={takes_from_S(ott,S)[:3]} olen={len(oo)} "
          f"| b-take@1263={has_take(btt,Q)} b-from1193={takes_from_S(btt,S)[:3]} blen={len(pp)}")

# TR-Q-side (cross-check): force d[Q:Q+L]==d[S:S+L] for L=8 (S intact, Q ctx changed)
dd = bytearray(d)
for k in range(3, 8):
    dd[Q+k] = dd[S+k]
ddx = bytes(dd)
oo, pp = enc(OP, ddx), enc(PB, ddx)
ott, _ = mb_takes(oo); btt, _ = mb_takes(pp)
print(f"Q-side L=8 lcp={lcp_at(ddx,S,Q)}: o-take@1263={has_take(ott,Q)} o-from1193={takes_from_S(ott,S)[:3]} "
      f"| b-take@1263={has_take(btt,Q)} b-from1193={takes_from_S(btt,S)[:3]}")

# Rival check: after S-side L=8, is (8,70) still unique at Q1263?
dd = bytearray(d)
for k in range(3, 8):
    dd[S+k] = dd[Q+k]
print("atlas Q1263 after S-side L8:", atlas(bytes(dd), Q)[:5])
