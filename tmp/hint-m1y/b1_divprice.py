#!/usr/bin/env python3
"""M1Y b1: s07-n4095 takes-frame DIV price under c64ea926+TC2N (y-divexp trial)."""
import sys, os
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/wt-m2tail-wavex/tmp/m2tail-x")
from mt import enc, mb_takes, has_take, split, ndivs, firstdivs, lcp_at
OP = R + "/tmp/portrepo/oracle_probe"
TB = R + "/tmp/wt-y-divexp/port/port_cli"   # trial = TC2N straight port
VDIR = R + "/tmp/verify-x/m8-full/vectors/"
STOCK = {"LZMESH_WC_TC2N": "0"}

d = open(VDIR + "s07-n4095-alphabet-0xe09.bin", "rb").read()
ob = enc(OP, d, "e09")
sb = enc(TB, d, "e09", STOCK)
tb = enc(TB, d, "e09", None)
ot, _ = mb_takes(ob); st, _ = mb_takes(sb); tt, _ = mb_takes(tb)
print(f"lens o={len(ob)} s={len(sb)} t={len(tb)} gaps s={abs(len(ob)-len(sb))} t={abs(len(ob)-len(tb))}")
print(f"ntakes o={len(ot)} s={len(st)} t={len(tt)} sdiv={ndivs(ot,st)} tdiv={ndivs(ot,tt)}")
print(f"sfd={firstdivs(ot,st)} tfd={firstdivs(ot,tt)}")
def blks(b):
    out = []
    for row in split(b):
        out.append((row[0], row[3] if len(row) > 3 else None, row[2] if len(row) > 2 else None))
    return out
print("blks o:", blks(ob))
print("blks s:", blks(sb))
print("blks t:", blks(tb))
# #115 region both sides
print("o#113-117:", [(M, run, ml, dd) for (M, run, ml, dd, *_x) in ot[113:118]])
print("t#113-117:", [(M, run, ml, dd) for (M, run, ml, dd, *_x) in tt[113:118]])
print("trial take@1263:", has_take(tt, 1263), " from-S1193:", [x[:4] for x in tt if x[0]-x[3] == 1193][:5])
print("oracle takes from S1193:", [(M, run, ml, dd) for (M, run, ml, dd, *_x) in ot if M-dd == 1193][:5])
# 3216 region: takes with M in [3300,3400] or S==3216
print("o takes M in [3320,3345]:", [(M, run, ml, dd) for (M, run, ml, dd, *_x) in ot if 3320 <= M <= 3345])
print("t takes M in [3320,3345]:", [(M, run, ml, dd) for (M, run, ml, dd, *_x) in tt if 3320 <= M <= 3345])
print("o takes S==3216:", [(M, run, ml, dd) for (M, run, ml, dd, *_x) in ot if M-dd == 3216][:4])
print("t takes S==3216:", [(M, run, ml, dd) for (M, run, ml, dd, *_x) in tt if M-dd == 3216][:4])
# over-serve / miss census beyond #115: by M
oms = set(x[0] for x in ot); tms = set(x[0] for x in tt)
over = sorted(tms - oms); miss = sorted(oms - tms)
print(f"over-serve (trial M not in oracle): n={len(over)} {over[:12]}")
print(f"miss (oracle M not in trial): n={len(miss)} {miss[:12]}")
# same-M different-shape count
both = oms & tms
shape = 0; ex = []
od = {x[0]: x for x in ot}; td = {x[0]: x for x in tt}
for m in sorted(both):
    if od[m][:4] != td[m][:4]:
        shape += 1
        if len(ex) < 8: ex.append((m, od[m][:4], td[m][:4]))
print(f"same-M diff-shape: n={shape} {ex}")
# where does +2 live: per-block lens
print("done")
