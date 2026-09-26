#!/usr/bin/env python3
"""M2T-tail: t-consume rule check. Per direct row: oracle vs tip-port vs
lane-port (1c551766 r0-win peek-store skip iff dist>19) take at tie-Q.
HEALED = lane==oracle != tip. EVO = lane != tip != oracle variants. SAME = no change.
Black-box enc-only. ZERO port/src."""
import sys, json, subprocess
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/hint-m2t")
from m2t_q6v2 import enc, mb_takes
OP = [R + "/tmp/portrepo/oracle_probe", "enc"]
PT = [R + "/tmp/wt-lane-4/build/port_cli", "enc"]
PL = [R + "/tmp/wt-t-consume/build/port_cli", "enc"]
V = R + "/tmp/verify-s/head-full/vectors/"
VH = R + "/tmp/verify-s/head-hold/vectors/"

def att(T, Q):
    at = [t for t in T if t[0] + t[1] == Q]
    return [(t[0], t[1], t[2], t[3], t[4]) for t in at]

def main():
    rows = [json.loads(l) for l in open(R + "/tmp/hint-m2t/q6_ties.jsonl")]
    direct = [r for r in rows if r.get("tb_do") is not None and r.get("tb_dp") is not None]
    import os
    for r in direct:
        Q = r["m"] + r["run"]
        vf = (V if os.path.exists(V + r["cell"]) else VH) + r["cell"]
        data = open(vf, "rb").read()
        To, _ = mb_takes(enc(OP, "e09", data))
        Tt, _ = mb_takes(enc(PT, "e09", data))
        Tl, _ = mb_takes(enc(PL, "e09", data))
        o, t, l = att(To, Q), att(Tt, Q), att(Tl, Q)
        so = o[0][2:4] if o else None
        st = t[0][2:4] if t else None
        sl = l[0][2:4] if l else None
        if sl == so and st != so:
            v = "HEALED"
        elif sl == st:
            v = "SAME"
        elif sl == so:
            v = "SAME-orboth"
        else:
            v = "EVO"
        print(f"{r['cell']} i{r['i']} Q{Q}: oracle={o} tip={t} lane={l} => {v}")
        # cell-level: full-stream IDENT?
        oo, pp, ll = enc(OP, "e09", data), enc(PT, "e09", data), enc(PL, "e09", data)
        print(f"   stream: tip-ident={oo == pp} lane-ident={oo == ll}")

if __name__ == "__main__":
    main()
