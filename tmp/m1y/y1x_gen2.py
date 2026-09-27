#!/usr/bin/env python3
"""m1y y1x_gen2: full underfire TR sweep + transplant-500 class probe."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m1y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
ot, _ = mb_takes(enc(OP, d)); bt, _ = mb_takes(enc(PB, d))
om = {t[0]: t for t in ot}
bm = {t[0]: t for t in bt}
under = []
for M, t in om.items():
    if M not in bm and t[2] == 3:
        a = atlas(d, M)
        if len(a) == 1:
            under.append((M, t[3], M - t[3], a[0][0]))
print(f"SOLE-underfires: {len(under)}")
for (Q, dd_, S, lcp0) in under:
    outs = []
    for L in (4, 5):
        dx = bytearray(d)
        for k in range(lcp0, L):
            dx[S+k] = dx[Q+k]
        btt, _ = mb_takes(enc(PB, bytes(dx)))
        hit = has_take(btt, Q, S=S)
        outs.append(f"L{L}={'TAKE' if hit else 'miss'}")
    print(f"Q={Q} S={S} d={dd_}: {' '.join(outs)}")

# transplant-500: TR-L5 there? lift-scan KO@[430,500)?
S, Q = 1193, 1263
shead, qhead = d[S:S+3], d[Q:Q+3]
Q2, S2 = 500, 430
base = bytearray(d)
base[S2:S2+3] = shead
base[Q2:Q2+3] = qhead
t = bytes(base)
btt, _ = mb_takes(enc(PB, t))
print(f"T500 base: b@500={has_take(btt,Q2)} atlas={atlas(t,Q2)[:3]}")
for L in (4, 5, 6):
    dx = bytearray(t)
    for k in range(3, L):
        dx[S2+k] = dx[Q2+k]
    btt2, _ = mb_takes(enc(PB, bytes(dx)))
    print(f"T500 L={L}: b@500={has_take(btt2,Q2)}")
# lift-scan KO@[S2,Q2) on transplant input
hits = []
for pos in range(S2, Q2):
    for v in ko_vals(t, pos)[:1]:
        dx = bytearray(t); dx[pos] = v
        btt3, _ = mb_takes(enc(PB, bytes(dx)))
        h = has_take(btt3, Q2, S=S2)
        if h:
            hits.append(pos)
            print(f"T500 LIFT pos={pos} take={h}", flush=True)
print(f"T500 lifts: {len(hits)} {hits}")
