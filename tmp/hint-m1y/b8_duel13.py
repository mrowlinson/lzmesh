#!/usr/bin/env python3
"""M1Y b8: s13 (2383,2384) adjacent-Q duel arms (KO cross + onset + transplant)."""
import sys
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/wt-m2tail-wavex/tmp/m2tail-x")
from mt import enc, mb_takes, has_take, ko_enc, lcp_at, atlas
OP = R + "/tmp/portrepo/oracle_probe"
TB = R + "/tmp/wt-y-divexp/port/port_cli"
FDIR = R + "/tmp/verify-x/m8-full/vectors/"
TC4 = {"LZMESH_VEB_TC": "4"}
d = open(FDIR + "s13-n65535-alphabet-0xe09.bin", "rb").read()
Qo, So, Lo = 2384, 624, 3   # o-shape (2384,9,3,1760)
Qp, Sp, Lp = 2383, 562, 3   # p-shape (2383,8,3,1821)
print(f"lcp(So,Qo)={lcp_at(d,So,Qo)} lcp(Sp,Qp)={lcp_at(d,Sp,Qp)} lcp(Sp,Qo)={lcp_at(d,Sp,Qo)} lcp(So,Qp)={lcp_at(d,So,Qp)}")
print(f"lcp(So,Qp)full: d[So:So+8]={d[So:So+8].hex()} d[Qp:Qp+8]={d[Qp:Qp+8].hex()}")
# KO cross: does KO@Sp make TC4-port take o-shape? KO@So make oracle take p-shape?
for pos, nm in ((Sp, "Sp562"), (So, "So624"), (Qp, "Qp2383"), (Qo, "Qo2384")):
    r = []
    for cli, cn, env in ((OP, "o", None), (TB, "t4", TC4)):
        arms = ko_enc(cli, d, "e09", pos, env, nval=1)
        for v, b in arms.items():
            t, _ = mb_takes(b)
            r.append(f"{cn}:o-shape={has_take(t,Qo,So,Lo) is not None},p-shape={has_take(t,Qp,Sp,Lp) is not None}")
    print(f"KO@{nm}: {' | '.join(r)}")
# onset pair
def onset(cli, Q, S, ml, env=None):
    full, _ = mb_takes(enc(cli, d, "e09", env))
    if has_take(full, Q, S, ml) is None: return None
    lo, hi = Q + ml, len(d)
    while lo < hi:
        mid = (lo + hi) // 2
        tk, _ = mb_takes(enc(cli, d[:mid], "e09", env))
        if has_take(tk, Q, S, ml) is not None: hi = mid
        else: lo = mid + 1
    return lo
print(f"onset o-shape@o={onset(OP,Qo,So,Lo)} o-shape@t4={onset(TB,Qo,So,Lo,TC4)} "
      f"p-shape@o={onset(OP,Qp,Sp,Lp)} p-shape@t4={onset(TB,Qp,Sp,Lp,TC4)}")
# transplant: plant o-triple (len3 @S624-shape) at visited Q'=1500-region TC4-served site
ct, _ = mb_takes(enc(TB, d, "e09", TC4))
cands = [(M, run, ml, dd) for (M, run, ml, dd, *_x) in ct if 1400 <= M <= 1600 and ml == 3 and run >= 20]
print(f"TC4 served len3 calm cands: {cands[:4]}")
if cands:
    Q2 = cands[0][0]; dd_o = Qo - So; S2 = Q2 - dd_o
    m = bytes(d[Qo:Qo+3])
    dd = bytearray(d); dd[Q2:Q2+3] = m; dd[S2:S2+3] = m
    t, _ = mb_takes(enc(TB, bytes(dd), "e09", TC4))
    print(f"transplant o-triple->Q'{Q2}: served={has_take(t,Q2,S2,3)} lcp-plant={lcp_at(bytes(dd),S2,Q2)}")
print("done")
