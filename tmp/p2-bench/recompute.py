#!/usr/bin/env python3
"""Independent recompute of bench_cmp.txt medians from bbase/bnew TSVs.
Usage: recompute.py <p2-bench-dir>
Method: per (corpus, level, op): MiB/s = inb (enc) or outb (dec) / MiB / (ns/1e9).
Median = statistics.median; p10/p90 = linear-interp quantile; uplift = (mo-mb)/mb*100.
Compares formatted output to bench_cmp.txt digit-by-digit.
"""
import glob, statistics, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else "."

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

base, opt = load(f"{SRC}/bbase"), load(f"{SRC}/bnew")
out = [f"base cells={len(base)} opt cells={len(opt)}"]
for corp in ("text-256k.bin", "mixed-128k.bin", "zeros-64k.bin"):
    for op in ("enc", "dec"):
        out.append(f"--- {corp} {op} ---")
        for lv in (0, 1, 5, 9):
            b, o = base.get((corp, lv, op), []), opt.get((corp, lv, op), [])
            if not b or not o:
                out.append(f"  L{lv}: missing")
                continue
            mb, mo = statistics.median(b), statistics.median(o)
            out.append(f"  L{lv}: base {mb:.2f} ({q(b,.1):.2f}-{q(b,.9):.2f}) "
                       f"opt {mo:.2f} ({q(o,.1):.2f}-{q(o,.9):.2f}) "
                       f"uplift {(mo-mb)/mb*100:+.1f}% n={len(b)}/{len(o)}")
recomputed = "\n".join(out) + "\n"
with open(f"{SRC}/bench_cmp.txt") as f:
    ref = f.read()
if recomputed == ref:
    print(f"RECOMP-VERDICT: MATCH digit-for-digit ({len(out)} lines, "
          f"base cells={len(base)} opt cells={len(opt)})")
else:
    print("RECOMP-VERDICT: MISMATCH")
    rl, cl = ref.splitlines(), recomputed.splitlines()
    for i, (a, b) in enumerate(zip(rl, cl)):
        if a != b:
            print(f"line {i+1}:\n  ref: {a}\n  new: {b}")
    if len(rl) != len(cl):
        print(f"line count ref={len(rl)} new={len(cl)}")
    sys.exit(1)
