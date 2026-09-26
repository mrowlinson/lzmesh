#!/usr/bin/env python3
# merge-8 setdiff: base vs trial findings.jsonl. caveman.
import json, sys
def load(p):
    d = {}
    for l in open(p):
        l = l.strip()
        if not l:
            continue
        r = json.loads(l)
        d[(r["input"], r["selector"])] = r
    return d
base, trial = load(sys.argv[1]), load(sys.argv[2])
bk, tk = set(base), set(trial)
print(f"base={len(bk)} trial={len(tk)}")
new = sorted(tk - bk)
healed = sorted(bk - tk)
print(f"NEW {len(new)}: {new}")
print(f"HEALED {len(healed)}: {healed}")
for k in sorted(bk & tk):
    b, t = base[k], trial[k]
    bg, tg = abs(b["o_len"] - b["p_len"]), abs(t["o_len"] - t["p_len"])
    same = "SAME" if (b["p_len"], b["p_sha"]) == (t["p_len"], t["p_sha"]) else (
        "CONV" if tg < bg else ("DIV" if tg > bg else "LAT"))
    if same != "SAME":
        print(f"EVO {k[0]} {k[1]} gap {bg}->{tg} {same} tsha={t['p_sha'][:8]}")
