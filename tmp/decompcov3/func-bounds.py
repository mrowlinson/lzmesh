#!/usr/bin/env python3
"""func bounds from nm -an. own file. usage: func-bounds.py <nm-an.txt> <needle-re> [text_lo_hex text_hi_hex]"""
import re, sys
nm_path, needle = sys.argv[1], sys.argv[2]
lo = int(sys.argv[3], 16) if len(sys.argv) > 3 else 0
hi = int(sys.argv[4], 16) if len(sys.argv) > 4 else (1 << 64)
rows = []
for line in open(nm_path):
    p = line.split()
    if len(p) < 3:
        continue
    try:
        a = int(p[0], 16)
    except ValueError:
        continue
    rows.append((a, p[1], p[2]))
rows.sort()
# next-code-symbol distance for t/T symbols
code = [(a, t, n) for (a, t, n) in rows if t in ('t', 'T')]
total = 0
print(f"# bounds from {nm_path} needle={needle} text=[{lo:#x},{hi:#x})")
for i, (a, t, n) in enumerate(code):
    if not re.search(needle, n):
        continue
    # next symbol of any type after a
    nxt = None
    for (b, bt, bn) in rows:
        if b > a:
            nxt = b
            break
    size = (nxt - a) if nxt else 0
    if lo <= a < hi:
        size = min(size, hi - a)
    total += size
    print(f"{a:#012x} {size:8d} {t} {n}")
print(f"# TOTAL size={total}")
