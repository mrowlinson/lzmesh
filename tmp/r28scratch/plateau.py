#!/usr/bin/env python3
"""plateau.py: per-rep-index medians for one cell+side (V0 plateau re-derive).

Usage: plateau.py <tsv-dir> <corpus-sub> <level> <op>
Rep index = row ordinal within (cell, file) (bench emits r=0..N-1 sequentially).
Prints rep1..repN medians across files + top-2 avg (plateau convention).
"""
import glob
import statistics
import sys

MIB = 1048576
d, csub, lv, op = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
reps = {}
for fn in sorted(glob.glob(f"{d}/run*.tsv")):
    ord = {}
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
        k = (c, l, o)
        i = ord.get(k, 0)
        ord[k] = i + 1
        reps.setdefault(i, []).append(num / MIB / (ns / 1e9))
meds = [statistics.median(reps[i]) for i in sorted(reps)]
print(f"cell {csub} L{lv} {op} {d}: rep medians: " + " ".join(f"{m:.2f}" for m in meds))
top2 = sorted(meds)[-2:]
print(f"top-2 avg: {(top2[0] + top2[1]) / 2:.2f}")
