#!/usr/bin/env python3
"""Land UNMOVED check: R22 port medians/bands (from recompute-land.txt cell
lines) vs R21 RANKING table (port median + band). UNMOVED = bands overlap.
HOLD flagship (text L9 enc) excluded (RECONFIRM covers it)."""
import re, sys

ro_re = re.compile(
    r"(\S+) L(\d) (\w+): port (\S+) \((\S+)-(\S+)\) "
    r"apple (\S+) \((\S+)-(\S+)\) port-vs-apple (\S+)% n=(\d+)/(\d+) (\S+)")
r22 = {}
with open(sys.argv[1]) as f:
    for line in f:
        m = ro_re.search(line)
        if m and 'port-vs-apple' in line and '[' not in line:
            c, lv, op = m.group(1), int(m.group(2)), m.group(3)
            if (c, lv, op) not in r22:
                r22[(c, lv, op)] = (float(m.group(4)), float(m.group(5)), float(m.group(6)))

corp_map = {'text-256k.bin': 'text', 'mixed-128k.bin': 'mixed', 'zeros-64k.bin': 'zeros'}
r21 = {}
row_re = re.compile(r"^\d+ \| (\w+) L(\d) (\w+) \| (\S+) \((\S+)-(\S+)\)")
with open(sys.argv[2]) as f:
    for line in f:
        m = row_re.search(line)
        if m:
            c = [k for k, v in corp_map.items() if v == m.group(1)][0]
            r21[(c, int(m.group(2)), m.group(3))] = (float(m.group(4)), float(m.group(5)), float(m.group(6)))

assert len(r22) == 24, len(r22)
assert len(r21) == 24, len(r21)
fails, rels = 0, []
for k in sorted(r22):
    if k == ('text-256k.bin', 9, 'enc'):
        continue
    m22, lo22, hi22 = r22[k]
    m21, lo21, hi21 = r21[k]
    overlap = not (hi22 < lo21 or lo22 > hi21)
    rel = (m22 - m21) / m21 * 100
    rels.append(rel)
    inside = lo21 <= m22 <= hi21
    if not overlap:
        fails += 1
        print(f"FAIL {k}: R22 {m22} ({lo22}-{hi22}) vs R21 {m21} ({lo21}-{hi21})")
print(f"UNMOVED: {23-fails}/23 overlap, rel range {min(rels):+.1f}%/{max(rels):+.1f}%")
