#!/usr/bin/env python3
# census_extract.py — compact gcov census beds (counted lines in ranges).
import re, sys
G, OUT = sys.argv[1], sys.argv[2]
RANGES = [tuple(map(int, r.split('-'))) for r in sys.argv[3].split(',')]
rows = {}
for ln in open(G):
    m = re.match(r'^\s*([0-9#=\-]+)\s*:\s*(\d+)\s*:(.*)$', ln)
    if m:
        rows[int(m.group(2))] = (m.group(1).strip(), m.group(3).rstrip())
src = open('enc-tip.c').read().splitlines()
with open(OUT, 'w') as f:
    f.write(f"# gcov census from {G} (11 encodes incl warmup; /11 per rep)\n")
    for lo, hi in RANGES:
        f.write(f"\n## L{lo}-{hi} {src[lo-1].strip()[:60]}\n")
        for i in range(lo, hi + 1):
            if i in rows:
                f.write(f"{rows[i][0]}:{i}:{src[i-1].rstrip()[:100]}\n")
print("wrote", OUT)
