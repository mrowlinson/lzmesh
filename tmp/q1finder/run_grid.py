#!/usr/bin/env python3
"""run_grid.py — sweep P x seeds for (a). Checkpoint per P row."""
import os, sys, json, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run_cell import run_one

ROOT = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder"

def grid(name, N, P0, d1, d2, L, seeds, dP=8, trials=7):
    rows = []
    for P in range(P0 - dP, P0 + dP + 1):
        for s in seeds:
            cn = f"{name}-P{P}-s{s}"
            try:
                r = run_one(cn, N, P, d1, d2, L, s, trials=trials)
            except Exception as e:
                r = {"name": cn, "N": N, "P": P, "seed": s, "error": repr(e)}
            rows.append(r)
            print(f"{cn} enc={r.get('enc')} ns={r.get('ns_min')} verdict={r.get('verdict')} ties={r.get('ties9')}", flush=True)
        # CHECKPOINT per P row
        ck = os.path.join(ROOT, "logs", f"{name}.checkpoint.jsonl")
        with open(ck, "a") as f:
            for r in rows[-len(seeds):]:
                f.write(json.dumps(r) + "\n")
        print(f"CHECKPOINT {name} P={P} done", flush=True)
    # write csv matrix
    csvp = os.path.join(ROOT, f"{name}.csv")
    with open(csvp, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["name","N","P","d1","d2","L","seed","enc","ns_min","ns_med","sha","nb","verdict","ties9","nties","l_d1","l_d2","fresh"])
        w.writeheader()
        for r in rows:
            if "error" in r:
                w.writerow({"name": r["name"], "N": r["N"], "P": r["P"], "seed": r["seed"], "verdict": "ERROR:"+r["error"][:80]})
            else:
                w.writerow({k: r.get(k) for k in ["name","N","P","d1","d2","L","seed","enc","ns_min","ns_med","sha","nb","verdict","nties","l_d1","l_d2","fresh"]} | {"ties9": str(r.get("ties9"))})
    return rows

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--N", type=int, required=True)
    ap.add_argument("--P0", type=int, required=True)
    ap.add_argument("--d1", type=int, default=12)
    ap.add_argument("--d2", type=int, default=40)
    ap.add_argument("--L", type=int, default=12)
    ap.add_argument("--seeds", default="1,2,3,4,5,6,7,8")
    ap.add_argument("--dP", type=int, default=8)
    ap.add_argument("--trials", type=int, default=7)
    a = ap.parse_args()
    seeds = [int(x) for x in a.seeds.split(",")]
    grid(a.name, a.N, a.P0, a.d1, a.d2, a.L, seeds, dP=a.dP, trials=a.trials)
