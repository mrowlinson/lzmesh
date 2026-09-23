#!/usr/bin/env python3
"""bl-callee census per func from llvm-objdump log. own file.
usage: bl-census.py <bounds.txt> <llvm-log> <nm-an.txt>
"""
import re, sys
bounds_p, log_p, nm_p = sys.argv[1], sys.argv[2], sys.argv[3]
funcs = []
for line in open(bounds_p):
    if line.startswith('#') or not line.strip():
        continue
    p = line.split()
    funcs.append((int(p[0], 16), int(p[1]), p[3]))
fnames = {n for (_, _, n) in funcs}
# nm addr->name
atable = {}
for line in open(nm_p):
    p = line.split()
    if len(p) >= 3:
        try:
            atable[int(p[0], 16)] = (p[1], p[2])
        except ValueError:
            pass
cur, bls = None, {n: [] for (_, _, n) in funcs}
br_indirect = {n: [] for (_, _, n) in funcs}
for line in open(log_p, errors='replace'):
    m = re.match(r'^([0-9a-f]+)\s+<(\S+)>:$', line.rstrip())
    if m:
        cur = m.group(2) if m.group(2) in fnames else None
        continue
    if cur is None:
        continue
    mb = re.search(r'\bbl\s+(0x[0-9a-f]+)', line)
    if mb:
        bls[cur].append((line.split(':')[0].strip(), int(mb.group(1), 16)))
        continue
    mi = re.search(r'\b(br|blr)\s+(x\d+)', line)
    if mi:
        br_indirect[cur].append((line.split(':')[0].strip(), mi.group(1) + ' ' + mi.group(2)))
for (a, s, n) in funcs:
    print(f"== {n} ==")
    from collections import Counter
    c = Counter(t for (_, t) in bls[n])
    for t, k in sorted(c.items()):
        sym = atable.get(t, ('?', '?'))
        print(f"  bl {t:#x} x{k} -> {sym[1]} [{sym[0]}]")
    if not c:
        print("  (no direct bl)")
    if br_indirect[n]:
        print(f"  indirect: {len(br_indirect[n])} (show 10): {br_indirect[n][:10]}")
    else:
        print("  (no indirect br/blr)")
