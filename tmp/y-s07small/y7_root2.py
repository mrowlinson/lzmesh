#!/usr/bin/env python3
"""y7: second root @1918 (port-overfire) — atlas, prefix, KO both sides."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
Q, S = 1918, 280  # port take (1918,4,3,1638)
print("atlas Q1918:", atlas(d, Q)[:4], "lcp(280,1918)=", lcp_at(d, S, Q))
for q in (1916, 1917, 1919, 1920):
    print(f"atlas Q{q}:", atlas(d, q)[:3])
ob, bb = enc(OP, d), enc(PB, d)
ot, _ = mb_takes(ob); bt, _ = mb_takes(bb)
print("o take@1918:", has_take(ot, Q), "o-from280:", takes_from_S(ot, S)[:3])
print("b take@1918:", has_take(bt, Q), "b-from280:", takes_from_S(bt, S)[:3])
print("prefix (take@1918?):")
for n in (1500, 1925, 2000, 2500, 3000, 4095):
    dd = d[:n]
    ott, _ = mb_takes(enc(OP, dd)); btt, _ = mb_takes(enc(PB, dd))
    print(f"  n={n}: o={has_take(ott,Q)} b={has_take(btt,Q)}")
for pos, nm in ((Q, "Q1918"), (S, "S280")):
    for v in ko_vals(d, pos, 1):
        dd = bytearray(d); dd[pos] = v
        oo, pp = enc(OP, bytes(dd)), enc(PB, bytes(dd))
        ott, _ = mb_takes(oo); btt, _ = mb_takes(pp)
        print(f"KO@{nm}: o-take@1918={has_take(ott,Q)} ontakes={len(ott)} olen={len(oo)} "
              f"| b-take@1918={has_take(btt,Q)} bntakes={len(btt)} blen={len(pp)}")
