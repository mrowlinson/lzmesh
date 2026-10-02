#!/usr/bin/env python3
# agg_sample.py — sample call-graph -> self/tree per symbol (+ top lines).
import re, sys
from collections import defaultdict
txt = open(sys.argv[1]).read()
g = txt.split("Call graph:")[1]
total = int(re.search(r"Call graph:\n\s+(\d+)", txt).group(1))
self_c = defaultdict(int)
line_c = defaultdict(int)
tree_c = defaultdict(int)
for m in re.finditer(r"^\s*\+\s*(!?)\s*(\d+)\s+(\S+)\s+\(in ([^)]+)\)[^\n]*?(?:(\S+\.c):(\d+))?\s*$", g, re.M):
    bang, n, sym, lib, src, ln = m.groups()
    n = int(n)
    if lib != "enc_loop13tip-g":
        continue
    if bang:
        self_c[sym] += n
        if src and ln:
            line_c[(sym, src, ln)] += n
    else:
        tree_c[sym] += n
print(f"total={total}")
print("== self by symbol (top 25):")
for s, n in sorted(self_c.items(), key=lambda x: -x[1])[:25]:
    print(f"  {n:6d} {100*n/total:5.1f}% {s}")
print("== tree by symbol (top 15):")
for s, n in sorted(tree_c.items(), key=lambda x: -x[1])[:15]:
    print(f"  {n:6d} {100*n/total:5.1f}% {s}")
print("== top self lines (top 25):")
for (s, src, ln), n in sorted(line_c.items(), key=lambda x: -x[1])[:25]:
    print(f"  {n:6d} {100*n/total:5.1f}% {s}:{ln}")
