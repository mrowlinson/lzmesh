#!/usr/bin/env python3
"""xproc: cross-process determinism of event bytes. Args: cell-spec run-tag."""
import sys, json
sys.path.insert(0, '.')
from probe import run_cell, CELLS
# B-cells: 1,5 (TEXT-L00), 37,41,45 (MIX-L00); A-cells: 2, 14
WANT = {1: "B", 5: "B", 37: "B", 41: "B", 45: "B", 2: "A", 14: "A", 31: "A"}
tag = sys.argv[1] if len(sys.argv) > 1 else "x"
out = {}
for idx, (corp, seed, alg, ltag) in enumerate(CELLS, start=1):
    if idx not in WANT: continue
    log = run_cell(idx, corp, seed, alg, ltag)
    evs = [(e["bi"], e["lane"], e["L"], e["C"], e["k"], e["final"], e["pad"])
            for e in log.get("events", [])]
    out[idx] = {"kind": WANT[idx], "eshat": log.get("eshat"),
                "enc_len": log.get("enc_len"), "events": evs}
    print(f"cell {idx} kind={WANT[idx]} esha={log.get('eshat')} enc={log.get('enc_len')} nev={len(evs)}")
json.dump(out, open(f"XPROC-{tag}.json", "w"), indent=1)
