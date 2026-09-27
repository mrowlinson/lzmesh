#!/usr/bin/env python3
"""m1y y1x_trans: transplant arm + underfire TR-generality scan (s07-n4095 e09)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m1y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
ot, _ = mb_takes(enc(OP, d)); bt, _ = mb_takes(enc(PB, d))

# --- underfire census: oracle takes with NO port take at same M, SOLE atlas ---
om = {t[0]: t for t in ot}
bm = {t[0]: t for t in bt}
under = []
for M, t in om.items():
    if M not in bm and t[2] == 3:
        a = atlas(d, M)
        if len(a) == 1:
            under.append((M, t[3], M - t[3], a[0][0]))
print(f"oracle len3 takes={sum(1 for t in ot if t[2]==3)} port-missed-SOLE={len(under)}")
for u in under[:12]:
    print(f"  Q={u[0]} d={u[1]} S={u[2]} lcp={u[3]}")

# TR L-sweep (S-side L=4/5) at first 4 underfires incl 1263/346
for (Q, dd_, S, lcp0) in under[:4]:
    outs = []
    for L in (4, 5):
        dx = bytearray(d)
        for k in range(lcp0, L):
            dx[S+k] = dx[Q+k]
        ddx = bytes(dx)
        btt, _ = mb_takes(enc(PB, ddx))
        hit = has_take(btt, Q, S=S)
        outs.append(f"L{L}={'TAKE' if hit else 'miss'}")
    print(f"Q={Q} S={S}: {' '.join(outs)}")

# --- transplant: plant (S1193-head, Q1263-head) pair at fresh (S'',Q'') same dist 70 ---
S, Q, DD = 1193, 1263, 70
shead, qhead = d[S:S+3], d[Q:Q+3]
print(f"pair shead={shead.hex()} qhead={qhead.hex()}")
for Q2 in (300, 500, 700, 900):
    S2 = Q2 - DD
    if S2 < 0:
        continue
    a = atlas(d, Q2)
    dx = bytearray(d)
    dx[S2:S2+3] = shead
    dx[Q2:Q2+3] = qhead
    ddx = bytes(dx)
    print(f"Q2={Q2} S2={S2} pre-atlas={a[:3]} post-lcp={lcp_at(ddx,S2,Q2)} post-atlas={atlas(ddx,Q2)[:3]}")
    btt, _ = mb_takes(enc(PB, ddx))
    print(f"  b@Q2={has_take(btt,Q2)} b-fromS2={takes_from_S(btt,S2)[:2]}")
    # causal control: Q-head only, S'' scrambled
    dx2 = bytearray(d)
    dx2[Q2:Q2+3] = qhead
    for k in range(3):
        dx2[S2+k] = (dx2[S2+k] + 0x37) & 0xFF
    btt2, _ = mb_takes(enc(PB, bytes(dx2)))
    print(f"  ctrl b@Q2={has_take(btt2,Q2)} b-fromS2={takes_from_S(btt2,S2)[:2]}")
