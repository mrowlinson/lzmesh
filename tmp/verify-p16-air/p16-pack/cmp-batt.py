#!/usr/bin/env python3
"""Compare base vs new battery finding sets. 0 NEW = new - base empty."""
import glob
import json
import sys


def load(pattern):
    finds, cells = [], 0
    for fn in sorted(glob.glob(pattern)):
        with open(fn) as f:
            for line in f:
                line = line.strip()
                if line:
                    finds.append(json.loads(line))
    return finds


def key(f):
    return (f.get("input"), f.get("selector"), f.get("check"),
            f.get("bucket"), f.get("o_sha"), f.get("p_sha"),
            f.get("o_len"), f.get("p_len"), f.get("side"),
            f.get("oracle"), f.get("port"))


def buckets(finds):
    b = {}
    for f in finds:
        b[f.get("bucket")] = b.get(f.get("bucket"), 0) + 1
    return b


def cmp_sets(name, bpat, npat):
    b, n = load(bpat), load(npat)
    bs, ns = set(map(key, b)), set(map(key, n))
    new = sorted(ns - bs)
    fixed = sorted(bs - ns)
    print(f"=== {name} ===")
    print(f"base findings={len(b)} buckets={buckets(b)}")
    print(f"new  findings={len(n)} buckets={buckets(n)}")
    print(f"NEW (in new, not base): {len(new)}")
    for k in new[:10]:
        print("  NEW:", k)
    print(f"FIXED (in base, not new): {len(fixed)}")
    for k in fixed[:10]:
        print("  FIXED:", k)
    return len(new), len(fixed)


ev = sys.argv[1]
tn = tf = 0
n, f = cmp_sets("FULL", f"{ev}/batt-base-full-s*/findings.jsonl",
                f"{ev}/batt-new-full-s*/findings.jsonl")
tn += n
tf += f
n, f = cmp_sets("HOLDOUT", f"{ev}/batt-base-hold-s0/findings.jsonl",
                f"{ev}/batt-new-hold-s0/findings.jsonl")
tn += n
tf += f
n, f = cmp_sets("FRESH", f"{ev}/batt-base-fresh-s0/findings.jsonl",
                f"{ev}/batt-new-fresh-s0/findings.jsonl")
tn += n
tf += f
print(f"TOTAL NEW={tn} FIXED={tf}")
sys.exit(0 if tn == 0 else 1)
