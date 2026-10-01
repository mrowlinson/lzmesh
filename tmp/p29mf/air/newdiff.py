#!/usr/bin/env python3
"""p29mf findings NEW/FIXED vs base (key = input+selector+check+bucket)."""
import json, sys

def load(p):
    rows = []
    with open(p) as f:
        for line in f:
            line = line.strip()
            if line:
                r = json.loads(line)
                rows.append((r["input"], r["selector"], r["check"], r["bucket"]))
    return set(rows)

base = load(sys.argv[1])
for p in sys.argv[2:]:
    var = load(p)
    new = sorted(var - base)
    fixed = sorted(base - var)
    print(f"{p}: base={len(base)} var={len(var)} NEW={len(new)} FIXED={len(fixed)}")
    for k in new[:10]:
        print("  NEW", k)
    for k in fixed[:10]:
        print("  FIXED", k)
