#!/usr/bin/env python3
"""m1y y2x_oroot: oracle lift-scan @1918 + TR-long visit proof + next-root classify."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m1y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
Q, S = 1918, 280
ot, _ = mb_takes(enc(OP, d)); bt, _ = mb_takes(enc(PB, d))
print(f"o@1918={has_take(ot,Q)} b@1918={has_take(bt,Q)} atlas1918={atlas(d,Q)[:4]} lcp={lcp_at(d,S,Q)}")

# TR-long S-side at 1918 (visit proof): oracle takes len>=?
for L in (4, 5, 6, 8, 12):
    dx = bytearray(d)
    for k in range(3, L):
        dx[S+k] = dx[Q+k]
    ddx = bytes(dx)
    ott, _ = mb_takes(enc(OP, ddx))
    print(f"TR L={L} lcp={lcp_at(ddx,S,Q)}: o@1918={has_take(ott,Q)} o-from280={takes_from_S(ott,S)[:2]}")

# oracle lift-scan KO@[0,1918) for p-shape (1918,*,3,1638)
def reveals(pos, v):
    dx = bytearray(d); dx[pos] = v
    oo = enc(OP, bytes(dx))
    ott, _ = mb_takes(oo)
    return has_take(ott, Q, S=S)
hits = []
for pos in range(0, Q):
    for v in ko_vals(d, pos)[:1]:
        t = reveals(pos, v)
        if t:
            hits.append(pos)
            print(f"O-LIFT pos={pos} take={t}", flush=True)
print(f"TOTAL o-lifts: {len(hits)} / 1918: {hits}")
for pos in hits:
    ok = sum(1 for v in ko_vals(d, pos) if reveals(pos, v))
    print(f"pos={pos}: value-indep {ok}/5 lcp(pos,Q)={lcp_at(d,pos,Q)} lcp(pos+1,Q)={lcp_at(d,pos+1,Q)}")

# next-root classify: fix input = TR-L5@1263 (S-side); o-vs-fixedport divs after #220
fx = bytearray(d)
for k in range(3, 5):
    fx[1193+k] = fx[1263+k]
fxd = bytes(fx)
fo, fp = enc(OP, fxd), enc(PB, fxd)
fot, _ = mb_takes(fo); fpt, _ = mb_takes(fp)
print(f"fixed-input: nt o/p={len(fot)}/{len(fpt)} ndiv={ndivs(fot,fpt)} fd={firstdivs(fot,fpt,12)}")
fd = firstdivs(fot, fpt, 12)
if fd:
    i0 = fd[0]
    for i in range(max(0, i0-1), min(len(fot), len(fpt), i0+4)):
        print(f"  #{i} o={fot[i][:4]} p={fpt[i][:4]}")
