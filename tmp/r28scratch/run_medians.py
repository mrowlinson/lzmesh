#!/usr/bin/env python3
"""run_medians.py: per-run median per cell per side (tripwire T3 screens).

Usage: run_medians.py <bbase-dir> <bnew-dir> <corpus-sub> <level> <op>
  corpus-sub: text | mixed | zeros (substring match on corpus field)
Prints per-run (run1..run10) base/opt medians (MiB/s) + run-min, from raw TSVs.
Same throughput convention as recompute28.py (enc=inb, dec=outb; ns==0 skip).
"""
import glob
import statistics
import sys

MIB = 1048576


def load(d, csub, lv, op):
    runs = {}
    for fn in sorted(glob.glob(f"{d}/run*.tsv")):
        vals = []
        for line in open(fn):
            if line.startswith("#"):
                continue
            p = line.rstrip("\n").split("\t")
            if len(p) != 6:
                continue
            c, l, o, inb, outb, ns = p[0], int(p[1]), p[2], int(p[3]), int(p[4]), int(p[5])
            if csub not in c or l != lv or o != op or ns == 0:
                continue
            num = inb if op == "enc" else outb
            vals.append(num / MIB / (ns / 1e9))
        import re
        m = re.search(r"run(\d+)\.tsv", fn)
        runs[int(m.group(1))] = vals
    return runs


bdir, ndir, csub, lv, op = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
b, n = load(bdir, csub, lv, op), load(ndir, csub, lv, op)
print(f"cell {csub} L{lv} {op}: per-run medians (n=7/rep-set)")
for r in sorted(b):
    bv, nv = b[r], n[r]
    print(f"run{r}: base med {statistics.median(bv):7.2f} min {min(bv):7.2f} | "
          f"opt med {statistics.median(nv):7.2f} min {min(nv):7.2f}")
