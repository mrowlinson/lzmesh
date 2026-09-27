#!/usr/bin/env python3
"""M1Y b4: TC4-residue triage s03#3215 s09#2005/#2589 s04#3592 (PROPOSED-BUT-LOST vs NEVER-PROPOSED)."""
import sys, time
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/wt-m2tail-wavex/tmp/m2tail-x")
from mt import enc, mb_takes, has_take, ko_enc, lcp_at, atlas
OP = R + "/tmp/portrepo/oracle_probe"
TB = R + "/tmp/wt-y-divexp/port/port_cli"
FDIR = R + "/tmp/verify-x/m8-full/vectors/"
TC4 = {"LZMESH_VEB_TC": "4"}
T0 = time.time()

def onset(cli, d, Q, S, ml, env=None):
    full, _ = mb_takes(enc(cli, d, "e09", env))
    if has_take(full, Q, S, ml) is None: return None
    lo, hi = Q + ml, len(d)
    while lo < hi:
        mid = (lo + hi) // 2
        tk, _ = mb_takes(enc(cli, d[:mid], "e09", env))
        if has_take(tk, Q, S, ml) is not None: hi = mid
        else: lo = mid + 1
    return lo

def cover(takes, Q):
    """takes spanning Q (M<=Q<M+ml) or nearest take at/after Q."""
    span = [x[:4] for x in takes if x[0] <= Q < x[0] + x[2]]
    after = [x[:4] for x in takes if x[0] >= Q][:2]
    before = [x[:4] for x in takes if x[0] < Q][-1:]
    return span, before, after

def liftscan(d, Qo, So, Lo, stride, refine=True):
    """stride prescan KO@[0,Qo) on TC4-port for o-shape reveal; refine hits."""
    hits = []
    for W in range(0, Qo, stride):
        dd = bytearray(d); dd[W] ^= 0xFF
        if dd[W] == d[W]: dd[W] ^= 0x01
        try: t, _ = mb_takes(enc(TB, bytes(dd), "e09", TC4))
        except Exception: continue
        if has_take(t, Qo, So, Lo) is not None: hits.append(W)
    lifts = []
    if refine:
        done = set()
        for W in hits:
            for V in range(max(0, W - stride + 1), min(Qo, W + stride)):
                if V in done: continue
                done.add(V)
                dd = bytearray(d); dd[V] ^= 0xFF
                if dd[V] == d[V]: dd[V] ^= 0x01
                try: t, _ = mb_takes(enc(TB, bytes(dd), "e09", TC4))
                except Exception: continue
                if has_take(t, Qo, So, Lo) is not None: lifts.append(V)
        return hits, sorted(lifts)
    return hits, None

def transplant(d, Qo, So, Lo, Qp_hint):
    """plant (So,Qo,len3) triple at visited Qp_hint (TC4-port-served len3 site)."""
    m = bytes(d[Qo:Qo+3]); dd_o = Qo - So
    S2 = Qp_hint - dd_o
    if S2 < 0: return None
    dd = bytearray(d)
    dd[Qp_hint:Qp_hint+3] = m; dd[S2:S2+3] = m
    d2 = bytes(dd)
    t, _ = mb_takes(enc(TB, d2, "e09", TC4))
    return has_take(t, Qp_hint, S2, 3)

jobs = [("s03-n16384-alphabet", 3215, 5), ("s09-n16384-alphabet", 2005, 5),
        ("s09-n16384-alphabet", 2589, 5), ("s04-n100000-alphabet", 3592, 9)]
seen = {}
for inp, takeidx, stride in jobs:
    key = inp
    if key not in seen:
        d = open(f"{FDIR}{inp}-0xe09.bin", "rb").read()
        ob = enc(OP, d, "e09"); cb = enc(TB, d, "e09", TC4)
        ot, _ = mb_takes(ob); ct, _ = mb_takes(cb)
        seen[key] = (d, ot, ct)
    d, ot, ct = seen[key]
    o = ot[takeidx]
    Qo, runo, Lo, do = o[0], o[1], o[2], o[3]; So = Qo - do
    print(f"===== {inp[:12]} o#{takeidx}=({Qo},{runo},{Lo},{do}) S={So} t={time.time()-T0:.0f}s", flush=True)
    print(f"  TC4-port take@Qo: {has_take(ct, Qo)}")
    span, before, after = cover(ct, Qo)
    print(f"  TC4-port span={span} before={before} after={after}")
    print(f"  atlas Qo-1={atlas(d,Qo-1)[:3]} Qo={atlas(d,Qo)[:3]} Qo+1={atlas(d,Qo+1)[:3]}")
    for pos, nm in ((Qo, "Q"), (So, "S")):
        r = []
        for cli, cn in ((OP, "o"), (TB, "t4")):
            arms = ko_enc(cli, d, "e09", pos, TC4 if cn == "t4" else None, nval=1)
            for v, b in arms.items():
                t, _ = mb_takes(b)
                r.append(f"{cn}:{has_take(t, Qo, So, Lo) is not None}")
        print(f"  KO@{nm}{pos}: {' '.join(r)}")
    print(f"  onset oracle={onset(OP,d,Qo,So,Lo)} TC4-port={onset(TB,d,Qo,So,Lo,TC4)}", flush=True)
    hits, lifts = liftscan(d, Qo, So, Lo, stride, refine=(stride <= 5))
    print(f"  LIFT(TC4,KO@[0,{Qo})s{stride}): prehits={len(hits)} {hits[:30]}", flush=True)
    if lifts is not None:
        print(f"  refined lifts n={len(lifts)} {lifts[:40]}", flush=True)
        # holder id for first 3 clusters
        cls = []
        for W in lifts:
            if cls and W - cls[-1][-1] <= 3: cls[-1].append(W)
            else: cls.append([W])
        for c in cls[:3]:
            W = c[len(c)//2]
            spanW, _, _ = cover(ct, W)
            atW = [x[:4] for x in ct if abs(x[0]-W) <= 2][:2]
            print(f"    cluster@{c[0]}..{c[-1]} span={spanW} at={atW}", flush=True)
    else:
        # s04 cheap: refine first 40 prescan hits only
        lifts2 = []
        for W in hits[:40]:
            for V in range(max(0, W-stride+1), min(Qo, W+stride)):
                dd = bytearray(d); dd[V] ^= 0xFF
                if dd[V] == d[V]: dd[V] ^= 0x01
                try: t, _ = mb_takes(enc(TB, bytes(dd), "e09", TC4))
                except Exception: continue
                if has_take(t, Qo, So, Lo) is not None: lifts2.append(V)
        print(f"  refined-first40 n={len(lifts2)} {sorted(lifts2)[:40]}", flush=True)
print(f"done t={time.time()-T0:.0f}s")
