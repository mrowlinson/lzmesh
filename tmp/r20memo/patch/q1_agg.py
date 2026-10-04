#!/usr/bin/env python3
"""q1_agg.py — Q1 dup-delta aggregation (R20 tL9-1 Q1).
Usage: q1_agg.py <cells.csv>
Skips smoke rows (first q-tL9-branch-tip-r1 block). Per (bin,mode,metric):
mean(r1,r2)/500 = per-rep; dup-tip = leaf marginal (lower bound).
"""
import csv
import sys
from collections import defaultdict

rows = list(csv.DictReader(open(sys.argv[1])))
# drop smoke block: first 3 data rows (q-tL9-branch-tip-r1 pre-matrix)
assert rows[0]["tag"] == "q-tL9-branch-tip-r1", rows[0]["tag"]
rows = rows[3:]
# drop voided tip-branch r1/r2 (outlier pair; superseded by r1b/r2b rerun)
rows = [r for r in rows if r["tag"] not in (
    "q-tL9-branch-tip-r1", "q-tL9-branch-tip-r2")]
# normalize rerun tags to tip r1/r2 for aggregation
for r in rows:
    if r["tag"] == "q-tL9-branch-tip-r1b":
        r["tag"] = "q-tL9-branch-tip-r1"
    elif r["tag"] == "q-tL9-branch-tip-r2b":
        r["tag"] = "q-tL9-branch-tip-r2"

agg = defaultdict(list)
for r in rows:
    assert r["tag"].startswith("q-tL9-"), r["tag"]
    _, _, mode, b, rep = r["tag"].split("-")[0:5]
    # tag form: q-tL9-<mode>-<bin...>-<rep>; bin may contain '_'
    rest = r["tag"][len("q-tL9-"):]
    mode2, rest2 = rest.split("-", 1)
    bin2, rep2 = rest2.rsplit("-", 1)
    agg[(bin2, mode2, r["metric"])].append(float(r["sum"]))

REPS = 500
perrep = {}
for k, v in sorted(agg.items()):
    assert len(v) == 2, (k, v)
    mean = sum(v) / 2 / REPS
    spread = abs(v[0] - v[1]) / 2 / ((v[0] + v[1]) / 2) * 100
    perrep[k] = (mean, spread)
    print("%s %s %s: r1=%.0f r2=%.0f perrep=%.0f spread=%.2f%%" % (
        k[0], k[1], k[2], v[0] / REPS, v[1] / REPS, mean, spread))

print("=== DELTAS vs tip (leaf marginals, lower bounds) ===")
for b in ("dup_split", "dup_hemit", "dup_probe"):
    for mode in ("branch", "l1d"):
        for met in ("branch", "taken_branch", "cycle", "ld_uop_spec",
                    "st_uop_spec", "l1d_miss_ld_spec", "l1d_miss_st_spec",
                    "l1d_writeback"):
            k1, k0 = (b, mode, met), ("tip", mode, met)
            if k1 in perrep and k0 in perrep:
                d = perrep[k1][0] - perrep[k0][0]
                pct = d / perrep[k0][0] * 100 if perrep[k0][0] else 0
                print("%s %s: %+.0f/rep (%+.2f%% of tip %s)" % (
                    b, met, d, pct, met))
