#!/usr/bin/env python3
"""plateau.py — R23-memo FORMAL bed: rep-position medians from gated TSVs.

Usage: plateau.py <bbase> <bnew> <cell-file-sub> <level> <op>
Prints per-rep-position median MiB/s over runs, both sides + pooled climb.
Rep order within a cell-file block = file order (bench.c emits r=0..N-1).
"""
import statistics as s
import sys

bbase, bnew, sub, level, op = sys.argv[1:6]


def load(d):
    # run -> cell applist in file order
    out = {}
    import glob
    for f in sorted(glob.glob(d + "/run*.tsv")):
        run = f.split("run")[1].split(".")[0]
        for ln in open(f):
            if ln.startswith("#"):
                continue
            p = ln.split()
            if len(p) != 6:
                continue
            if sub in p[0] and p[1] == level and p[2] == op:
                ns = int(p[5])
                mib = float(p[3]) / ns * 1000.0
                out.setdefault(run, []).append(mib)
    return out


for name, d in (("bbase", bbase), ("bnew", bnew)):
    runs = load(d)
    nrep = min(len(v) for v in runs.values())
    print("== %s %s L%s %s (%d runs x %d reps)" % (name, sub, level, op,
                                                  len(runs), nrep))
    pos = []
    for r in range(nrep):
        vals = [runs[k][r] for k in runs]
        pos.append(s.median(vals))
    for r, m in enumerate(pos):
        print("rep%d %.2f" % (r + 1, m))
    print("climb rep1>rep%d %+.2f%%" % (nrep, (pos[-1] - pos[0]) / pos[0] * 100))
    print("plateau rep5-7 spread %.2f%%" % (
        (max(pos[4:]) - min(pos[4:])) / pos[4] * 100 if nrep >= 7 else -1))
