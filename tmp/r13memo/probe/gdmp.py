#!/usr/bin/env python3
# gdmp.py lo hi — gcov counts + source for a line range.
import re, sys
rows = {}
for ln in open('enc-tip.c.gcov'):
    m = re.match(r'^\s*([0-9#=\-]+)\s*:\s*(\d+)\s*:', ln)
    if m:
        c = m.group(1).strip()
        rows[int(m.group(2))] = None if set(c) - set('0123456789') else int(c)
src = open('enc-tip.c').read().splitlines()
for i in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    c = rows.get(i)
    print(f"{'#####' if c is None else f'{c:7d}'}:{i}:{src[i-1][:90]}")
