#!/usr/bin/env python3
"""m1y y2x_r2195b: clean rival-kill (KO@S1907) + oracle lift-scan @2195."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m1y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
# clean rival kill: KO@S1907 kills o@2196, Q2195 bytes intact
for v in ko_vals(d, 1907)[:3]:
    dx = bytearray(d); dx[1907] = v
    tt, _ = mb_takes(enc(OP, bytes(dx)))
    print(f"o KO@S1907={v:#04x}: o@2196={has_take(tt,2196)} o@2195={has_take(tt,2195)}")
# oracle lift-scan KO@[0,2195) for take@2195 (any len>=3)
def reveals(pos, v):
    dx = bytearray(d); dx[pos] = v
    tt, _ = mb_takes(enc(OP, bytes(dx)))
    return has_take(tt, 2195)
hits = []
for pos in range(0, 2195):
    for v in ko_vals(d, pos)[:1]:
        t = reveals(pos, v)
        if t:
            hits.append((pos, t[:4]))
            print(f"O-LIFT@2195 pos={pos} take={t[:4]}", flush=True)
print(f"TOTAL: {len(hits)}: {hits}")
for pos, _ in hits:
    ok = sum(1 for v in ko_vals(d, pos) if reveals(pos, v))
    print(f"pos={pos}: value-indep {ok}/5 lcp={lcp_at(d,pos,2195)}")
