#!/usr/bin/env python3
"""massrank.py — R25-memo: rank functions by block-count mass from llvm-profdata show.
Usage: massrank.py <show-all.txt> [topn]
Prints: total + ranked (sum, max, nblocks, fn)."""
import re
import sys

path = sys.argv[1]
topn = int(sys.argv[2]) if len(sys.argv) > 2 else 30
fn = None
rows = []
for l in open(path):
    m = re.match(r'  (\S[^:]*:)?(\S+):$', l.rstrip())
    if m:
        fn = m.group(2)
        continue
    m = re.match(r'    Block counts: \[(.*)\]', l)
    if m and fn:
        xs = [x for x in m.group(1).split(',') if x.strip()]
        b = [int(x) for x in xs]
        if b:
            rows.append((sum(b), max(b), len(b), fn))
        fn = None
rows.sort(reverse=True)
tot = sum(s for s, _, _, _ in rows)
print('total', tot)
for s, mx, n, f in rows[:topn]:
    print(f'{s} ({s / tot * 100:.1f}%) max={mx} nb={n} {f}')
