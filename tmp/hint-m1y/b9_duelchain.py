#!/usr/bin/env python3
"""M1Y b9: s13 duel-chain pairs 2-4 (2nd/3rd/4th datum for p-shape reject discriminant)."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/wt-m2tail-wavex/tmp/m2tail-x")
from mt import enc, mb_takes, lcp_at, atlas
OP = R + "/tmp/portrepo/oracle_probe"
TB = R + "/tmp/wt-y-divexp/port/port_cli"
FDIR = R + "/tmp/verify-x/m8-full/vectors/"
TC4 = {"LZMESH_VEB_TC": "4"}
d = open(FDIR + "s13-n65535-alphabet-0xe09.bin", "rb").read()
ob = enc(OP, d, "e09"); cb = enc(TB, d, "e09", TC4)
ot, _ = mb_takes(ob); ct, _ = mb_takes(cb)
oms = set(x[0] for x in ot); cms = set(x[0] for x in ct)
over = sorted(cms - oms); miss = sorted(oms - cms)
od = {x[0]: x for x in ot}; cd = {x[0]: x for x in ct}
# pair each miss with nearest over within +-4
used = set(); pairs = []
for m in miss[:60]:
    best = None
    for o in over:
        if o in used: continue
        if abs(o - m) <= 4:
            best = o; break
    if best is not None:
        used.add(best); pairs.append((m, best))
print(f"pairs n={len(pairs)}")
for m, o in pairs[:8]:
    om = od[m]; cp = cd[o]
    So = m - om[3]; Sp = o - cp[3]
    print(f"miss Q{m}(run{om[1]},len{om[2]},d{om[3]},S{So}) vs over Q{o}(run{cp[1]},len{cp[2]},d{cp[3]},S{Sp}): "
          f"dO<dP={om[3]<cp[3]} SO>SP(newer)={So>Sp} "
          f"lcpSo={lcp_at(d,So,m)} lcpSp={lcp_at(d,Sp,o)} lcpSp@Qm={lcp_at(d,Sp,m)} lcpSo@Qp={lcp_at(d,So,o)} "
          f"atlasQm={atlas(d,m)[:2]} atlasQp={atlas(d,o)[:2]}")
print("done")
