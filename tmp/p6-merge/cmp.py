#!/usr/bin/env python3
"""Compare base vs opt bench dirs: median MiB/s + uplift."""
import glob
import statistics
import sys


def load(d):
    cells = {}
    for fn in sorted(glob.glob(f"{d}/run*.tsv")):
        with open(fn) as f:
            for line in f:
                p = line.rstrip("\n").split("\t")
                if len(p) != 6:
                    continue
                corpus, level, op, inb, outb, ns = p
                level, inb, outb, ns = int(level), int(inb), int(outb), int(ns)
                if ns == 0:
                    continue
                mib = (inb if op == "enc" else outb) / 1048576 / (ns / 1e9)
                cells.setdefault((corpus, level, op), []).append(mib)
    return cells


def q(v, f):
    v = sorted(v)
    i = (len(v) - 1) * f
    lo, hi = int(i), min(int(i) + 1, len(v) - 1)
    return v[lo] + (v[hi] - v[lo]) * (i - lo)


base, opt = load(sys.argv[1]), load(sys.argv[2])
print(f"base cells={len(base)} opt cells={len(opt)}")
for corp in ("text-256k.bin", "mixed-128k.bin", "zeros-64k.bin"):
    for op in ("enc", "dec"):
        print(f"--- {corp} {op} ---")
        for lv in (0, 1, 5, 9):
            b, o = base.get((corp, lv, op), []), opt.get((corp, lv, op), [])
            if not b or not o:
                print(f"  L{lv}: missing");
                continue
            mb, mo = statistics.median(b), statistics.median(o)
            print(f"  L{lv}: base {mb:.2f} ({q(b,.1):.2f}-{q(b,.9):.2f}) "
                  f"opt {mo:.2f} ({q(o,.1):.2f}-{q(o,.9):.2f}) "
                  f"uplift {(mo-mb)/mb*100:+.1f}% n={len(b)}/{len(o)}")
