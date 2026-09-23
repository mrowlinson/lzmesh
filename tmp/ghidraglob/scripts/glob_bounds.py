#!/usr/bin/env python3
"""glob_bounds.py (own derivation) — nm next-symbol distances. usage: glob_bounds.py BINARY [NEEDLE]"""
import subprocess, sys
binary = sys.argv[1]
needle = sys.argv[2] if len(sys.argv) > 2 else None
out = subprocess.run(["nm", "-an", binary], capture_output=True, text=True)
rows = []
for line in out.stdout.splitlines():
    p = line.split()
    if len(p) < 3:
        continue
    try:
        addr = int(p[0], 16)
    except ValueError:
        continue
    rows.append((addr, p[1], p[2]))
rows.sort()
total = 0
for i, (a, t, n) in enumerate(rows):
    size = rows[i + 1][0] - a if i + 1 < len(rows) else 0
    if needle is None or needle in n:
        print(f"{a:#x} +{size} {t} {n}")
        if t in ("t", "T"):
            total += size
if needle is not None:
    print(f"TOTAL-CODE-SPAN {total}")
