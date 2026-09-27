#!/usr/bin/env python3
"""y1: #115 finder-visit beds — atlas, onset, KO causality, litrun-visit proof."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from y_common import *

d = load_vec("s07-n4095-alphabet-0xe09.bin")
Q, S = 1263, 1193

# 1. atlas @1263 + neighbors
print("atlas Q1263:", atlas(d, Q))
print("lcp(1193,1263) =", lcp_at(d, S, Q))
for q in (1260, 1261, 1262, 1264, 1265, 1266):
    print(f"atlas Q{q}:", atlas(d, q)[:4])

# 2. takes from S1193 + at Q1263, all arms
ob, bb, nb = enc(OP, d), enc(PB, d), enc(TC2, d)
ot, _ = mb_takes(ob); bt, _ = mb_takes(bb); nt, _ = mb_takes(nb)
for nm, t in (("o", ot), ("b", bt), ("n", nt)):
    print(f"{nm} takes-from-S1193:", takes_from_S(t, S))
    print(f"{nm} take@Q1263:", has_take(t, Q))
    # port take covering 1263?
    cov = [(M, run, ml, dd) for (M, run, ml, dd, isn, slot, blk) in t
           if M <= Q < M + ml or (M > Q and M - run <= Q)]
    print(f"{nm} takes touching 1263:", cov[:3])

# 3. prefix onset sweep: who takes @1263 when?
print("prefix onset (take@1263 / take-from-1193 / nlen):")
for n in (700, 1000, 1263, 1264, 1270, 1300, 1400, 1500, 2000, 3000, 4095):
    dd = d[:n]
    oo, pp, nn = enc(OP, dd), enc(PB, dd), enc(TC2, dd)
    ott, _ = mb_takes(oo); btt, _ = mb_takes(pp); ntt, _ = mb_takes(nn)
    print(f"  n={n}: o@{1263 if has_take(ott,Q) else '--'}/{len(oo)} "
          f"b@{1263 if has_take(btt,Q) else '--'}/{len(pp)} "
          f"n@{1263 if has_take(ntt,Q) else '--'}/{len(nn)} "
          f"o-from1193={takes_from_S(ott,S)[:2]} b-from1193={takes_from_S(btt,S)[:2]}")

# 4. KO causality (1 val each; value-indep in y2)
for pos, nm in ((Q, "Q1263"), (S, "S1193")):
    for v in ko_vals(d, pos, 1):
        dd = bytearray(d); dd[pos] = v
        oo, pp = enc(OP, bytes(dd)), enc(PB, bytes(dd))
        ott, _ = mb_takes(oo); btt, _ = mb_takes(pp)
        print(f"KO@{nm}={v:#x}: o-take@1263={has_take(ott,Q)} "
              f"o-from1193={takes_from_S(ott,S)[:2]} ontakes={len(ott)} olen={len(oo)} "
              f"| b-take@1263={has_take(btt,Q)} bntakes={len(btt)} blen={len(pp)}")

# 5. litrun-visit proof: KO sweep inside port litrun [1263,1278) — does port notice each pos?
print("port litrun-visit KO sweep (blen delta + takes@1263):")
base_len = len(bb)
for pos in range(1263, 1279):
    v = ko_vals(d, pos, 1)[0]
    dd = bytearray(d); dd[pos] = v
    pp = enc(PB, bytes(dd))
    btt, _ = mb_takes(pp)
    print(f"  KO@{pos}: dlen={len(pp)-base_len:+d} take@1263={has_take(btt,Q)} ntakes={len(btt)}")
