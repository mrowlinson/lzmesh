#!/usr/bin/env python3
"""M1Y b7: s13-n65535 (hardest cell) TC4-state + #319 triage lite for HINT push."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/wt-m2tail-wavex/tmp/m2tail-x")
from mt import enc, mb_takes, has_take, ko_enc, lcp_at, atlas, ndivs, firstdivs
OP = R + "/tmp/portrepo/oracle_probe"
TB = R + "/tmp/wt-y-divexp/port/port_cli"
FDIR = R + "/tmp/verify-x/m8-full/vectors/"
STOCK = {"LZMESH_WC_TC2N": "0"}; TC4 = {"LZMESH_VEB_TC": "4"}
d = open(FDIR + "s13-n65535-alphabet-0xe09.bin", "rb").read()
ob = enc(OP, d, "e09"); sb = enc(TB, d, "e09", STOCK)
tb = enc(TB, d, "e09", None); cb = enc(TB, d, "e09", TC4)
ot, _ = mb_takes(ob); st, _ = mb_takes(sb); tt, _ = mb_takes(tb); ct, _ = mb_takes(cb)
print(f"lens o={len(ob)} s={len(sb)} t={len(tb)} c4={len(cb)}")
print(f"ntakes o={len(ot)} s={len(st)} t={len(tt)} c4={len(ct)}")
print(f"sdiv={ndivs(ot,st)} tdiv={ndivs(ot,tt)} c4div={ndivs(ot,ct)}")
print(f"sfd={firstdivs(ot,st)} tfd={firstdivs(ot,tt)} c4fd={firstdivs(ot,ct)}")
# #319 context both sides (TC4 frame)
o = ot[319]
Qo, runo, Lo, do = o[0], o[1], o[2], o[3]; So = Qo - do
print(f"o#319=({Qo},{runo},{Lo},{do}) S={So}")
print(f"TC4-port take@Qo: {has_take(ct, Qo)}")
print(f"TC4 takes near Qo:", [(M, run, ml, dd) for (M, run, ml, dd, *_x) in ct if Qo-10 <= M <= Qo+10])
print(f"oracle takes near Qo:", [(M, run, ml, dd) for (M, run, ml, dd, *_x) in ot if Qo-10 <= M <= Qo+10])
print(f"atlas Qo-1={atlas(d,Qo-1)[:3]} Qo={atlas(d,Qo)[:3]} Qo+1={atlas(d,Qo+1)[:3]}")
for pos, nm in ((Qo, "Q"), (So, "S")):
    r = []
    for cli, cn, env in ((OP, "o", None), (TB, "t4", TC4)):
        arms = ko_enc(cli, d, "e09", pos, env, nval=1)
        for v, b in arms.items():
            t, _ = mb_takes(b)
            r.append(f"{cn}:{has_take(t, Qo, So, Lo) is not None}")
    print(f"KO@{nm}{pos}: {' '.join(r)}")
# over-serve/miss census TC4 frame
oms = set(x[0] for x in ot); cms = set(x[0] for x in ct)
over = sorted(cms - oms); miss = sorted(oms - cms)
print(f"TC4 over-serve n={len(over)} {over[:15]}")
print(f"TC4 miss n={len(miss)} {miss[:15]}")
# same-M diff-shape sample
od = {x[0]: x for x in ot}; cd = {x[0]: x for x in ct}
n = 0; ex = []
for m in sorted(oms & cms):
    if od[m][:4] != cd[m][:4]:
        n += 1
        if len(ex) < 6: ex.append((m, od[m][:4], cd[m][:4]))
print(f"same-M diff-shape n={n} {ex}")
print("done")
