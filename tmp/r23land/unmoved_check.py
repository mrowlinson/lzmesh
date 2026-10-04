#!/usr/bin/env python3
"""Land UNMOVED check R23: R23 tip-port median inside R22 tip-port band + overlap.
Parses recompute-out per-cell lines (port med ... bands). zL0d floor excluded (24th)."""
import re, sys

def load(fn):
    cells = {}
    for line in open(fn):
        m = re.match(r"\s+(\S+) L(\d) (enc|dec): port (\S+) \((\S+)-(\S+)\)", line)
        if m:
            c, l, op = m.group(1), m.group(2), m.group(3)
            cells[(c, l, op)] = tuple(float(x) for x in m.group(4, 5, 6))
    return cells

r22, r23 = load(sys.argv[1]), load(sys.argv[2])
assert len(r22) == 24 and len(r23) == 24, (len(r22), len(r23))
unmoved, rels = 0, []
for k in sorted(r22):
    if k[0].startswith("zeros") and k[1] == "0" and k[2] == "dec":
        print(f"SKIP floor {k}")
        continue
    m22, lo22, hi22 = r22[k]
    m23, lo23, hi23 = r23[k]
    inside = lo22 <= m23 <= hi22
    overlap = not (hi23 < lo22 or hi22 < lo23)
    rel = (m23 - m22) / m22 * 100
    rels.append(rel)
    ok = inside and overlap
    unmoved += ok
    flag = "OK " if ok else "MOVE"
    print(f"{flag} {k[0][:5]} L{k[1]}{k[2][0]}: r22 {m22} [{lo22}-{hi22}] r23 {m23} [{lo23}-{hi23}] rel {rel:+.1f}%")
print(f"UNMOVED {unmoved}/23 rel-range {min(rels):+.1f}/{max(rels):+.1f}")
