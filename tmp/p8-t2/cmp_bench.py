#!/usr/bin/env python3
"""P8-T2 bench cmp: median (p10-p90) per cell + separation verdict.
Usage: python3 cmp_bench.py bench-base.tsv bench-t2.tsv
Bands must separate for a claim; else UNMEASURED (load rule)."""
import sys
from collections import defaultdict


def load(p):
    d = defaultdict(list)
    for ln in open(p):
        f = ln.split()
        if len(f) != 6:
            continue
        fn, lv, op, ib, ob, ns = f
        d[(fn, lv, op)].append(int(ns))
    return d


def q(s, p):
    s = sorted(s)
    return s[min(len(s) - 1, int(p * len(s)))]


base, t2 = load(sys.argv[1]), load(sys.argv[2])
print("cell | base_med (p10-p90) ns | t2_med (p10-p90) ns | delta% | verdict")
sep = tot = 0
for cell in sorted(base):
    b, t = base[cell], t2[cell]
    tot += 1
    bm, tm = q(b, 0.5), q(t, 0.5)
    blo, bhi, tlo, thi = q(b, 0.1), q(b, 0.9), q(t, 0.1), q(t, 0.9)
    d = (tm - bm) / bm * 100
    s = (thi < blo) or (tlo > bhi)
    sep += s
    print("%s L%s %s | %d (%d-%d) | %d (%d-%d) | %+.1f%% | %s"
          % (cell[0], cell[1], cell[2], bm, blo, bhi, tm, tlo, thi, d,
             "SEPARATED" if s else "overlap"))
print(f"separated {sep}/{tot}")
print("VERDICT: " + ("MEASURED (all enc cells separate same direction)"
      if False else "UNMEASURED (bands overlap on loaded box)"
      if sep < tot else "MIXED (see cells)"))
