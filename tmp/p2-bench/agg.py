#!/usr/bin/env python3
"""Aggregate bench TSVs: median (p10-p90) MiB/s per cell + size check."""
import glob
import statistics
import sys

PERF_SIZE = {  # (corpus, level) -> bytes, port/docs/PERF.md baseline
    ("text-256k.bin", 0): 138269, ("text-256k.bin", 1): 82232,
    ("text-256k.bin", 5): 79704, ("text-256k.bin", 9): 79169,
    ("mixed-128k.bin", 0): 87875, ("mixed-128k.bin", 1): 34181,
    ("mixed-128k.bin", 5): 32799, ("mixed-128k.bin", 9): 32708,
    ("zeros-64k.bin", 0): 79, ("zeros-64k.bin", 1): 27,
    ("zeros-64k.bin", 5): 27, ("zeros-64k.bin", 9): 27,
}


def load(pattern):
    cells = {}
    sizes = {}
    n = 0
    for fn in sorted(glob.glob(pattern)):
        with open(fn) as f:
            for line in f:
                p = line.rstrip("\n").split("\t")
                if len(p) != 6:
                    continue
                corpus, level, op, inb, outb, ns = p
                level, inb, outb, ns = int(level), int(inb), int(outb), int(ns)
                if ns == 0:
                    print(f"drop ns=0 sample: {corpus} L{level} {op}", file=sys.stderr)
                    continue
                if op == "enc":
                    sizes[(corpus, level)] = outb
                    mib = inb / 1048576 / (ns / 1e9)
                else:
                    mib = outb / 1048576 / (ns / 1e9)
                cells.setdefault((corpus, level, op), []).append(mib)
                n += 1
    return cells, sizes, n


def q(v, f):
    v = sorted(v)
    i = (len(v) - 1) * f
    lo, hi = int(i), min(int(i) + 1, len(v) - 1)
    return v[lo] + (v[hi] - v[lo]) * (i - lo)


def main(d):
    cells, sizes, n = load(f"{d}/run*.tsv")
    print(f"samples={n} cells={len(cells)}")
    bad = 0
    for k, v in sorted(sizes.items()):
        ok = "OK " if PERF_SIZE.get(k) == v else "SIZE-DIFF"
        if PERF_SIZE.get(k) != v:
            bad += 1
        print(f"{ok} size {k[0]} L{k[1]}: {v} (perf {PERF_SIZE.get(k)})")
    for corp in ("text-256k.bin", "mixed-128k.bin", "zeros-64k.bin"):
        for op in ("enc", "dec"):
            row = []
            for lv in (0, 1, 5, 9):
                v = cells.get((corp, lv, op), [])
                row.append(f"L{lv} {statistics.median(v):.2f} "
                           f"({q(v, .1):.2f}-{q(v, .9):.2f})" if v else f"L{lv} -")
            print(f"{corp} {op}: " + " | ".join(row))
    return bad


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1]) else 0)
