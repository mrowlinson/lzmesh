#!/usr/bin/env python3
"""M2T-tail: eviction-trace upgrade for Q1 OTHERs. For each valid (preok,
non-covered) OTHER probe: OTHER-src = Q'-d_other. If OTHER-src < tie-Q AND
OTHER-src is an oracle take-query (=> stored) AND len_other>=3 (same h3-slot),
then planted-src was evicted BEFORE tie-Q => SHADOW-AT-TIE proven.
0 new encs (1 enc/cell cached takes; reads v2 jsonl)."""
import sys, json, os
R = "/Users/mrowlinson/Projects/LZMESH-cleanroom"
sys.path.insert(0, R + "/tmp/hint-m2t")
from m2t_q6v2 import enc, mb_takes
OP = [R + "/tmp/portrepo/oracle_probe", "enc"]
V = R + "/tmp/verify-s/head-full/vectors/"
VH = R + "/tmp/verify-s/head-hold/vectors/"

def main():
    rows = [json.loads(l) for l in open(R + "/tmp/hint-m2t-tail/q1_transplant_v2.jsonl")]
    cache = {}
    for r in rows:
        Q = r["Q"]
        vf = (V if os.path.exists(V + r["cell"]) else VH) + r["cell"]
        if vf not in cache:
            data = open(vf, "rb").read()
            T, _ = mb_takes(enc(OP, "e09", data))
            qs = set(t[0] + t[1] for t in T)
            cache[vf] = (data, qs)
        data, qs = cache[vf]
        for p in r["probes"]:
            if p.get("v") != "OTHER" or not p.get("preok"):
                continue
            at = p["at"][0]
            osrc = p["Qp"] - at[3]
            ol = at[2]
            src = r["src_o"] if p["tag"] == "o" else r["src_p"]
            verdict = ("EVICT-PRE-TIE" if (osrc < Q and osrc in qs and ol >= 3)
                       else "post-tie/other" if osrc >= Q else
                       ("len2-weak" if ol < 3 else "osrc-not-query"))
            print(f"{r['cell']} i{r['i']} {p['tag']} Qp{p['Qp']}: OTHER d{at[3]} "
                  f"l{ol} osrc={osrc} {'<' if osrc < Q else '>='}Q{Q} "
                  f"osrc-query={osrc in qs} => {verdict} (planted src={src})")

if __name__ == "__main__":
    main()
