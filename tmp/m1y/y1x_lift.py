#!/usr/bin/env python3
"""m1y y1x_lift: independent port lift-scan KO@[0,1263) for o-shape reveal at Q1263.
o-shape = take @1263 from S1193 (any len>=3). Value-indep on hits + holder atlas roles."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m1y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
Q, S = 1263, 1193
ob = enc(OP, d); ot, _ = mb_takes(ob)
print("o@1263:", has_take(ot, Q))

def reveals(pos, v):
    dd = bytearray(d); dd[pos] = v
    try:
        pp = enc(PB, bytes(dd))
    except AssertionError:
        return None
    btt, _ = mb_takes(pp)
    return has_take(btt, Q, S=S)

hits = []
for pos in range(0, Q):
    for v in ko_vals(d, pos)[:1]:
        t = reveals(pos, v)
        if t:
            hits.append((pos, v, t[1], t[2], t[3]))
            print(f"LIFT pos={pos} v={v:#04x} take={t}", flush=True)
print(f"TOTAL lifts: {len(hits)} / 1263")
print("hit pos:", [h[0] for h in hits])

# value-independence on each hit + holder context (lcp(holder,Q), holder take-role)
bt, _ = mb_takes(enc(PB, d))
for (pos, v0, run, ml, dd_) in hits:
    ok = 0; tot = 0
    for v in ko_vals(d, pos):
        tot += 1
        if reveals(pos, v):
            ok += 1
    # holder role: which base port take covers pos?
    cover = [(M, r, l, x) for (M, r, l, x, i, s, b) in bt if M <= pos < M + l]
    print(f"pos={pos}: value-indep {ok}/{tot} lcp(pos,Q)={lcp_at(d,pos,Q)} "
          f"lcp(pos+1,Q)={lcp_at(d,pos+1,Q)} lcp(pos,Q+1)={lcp_at(d,pos,Q+1)} cover={cover[:2]}")

# 854 adjudication: exhaustive values + neighbor takes check
print("--- 854 adjudication ---")
for v in ko_vals(d, 854):
    print(f"854 v={v:#04x}: {reveals(854, v)}")
