#!/usr/bin/env python3
"""r19memo clean fusion-shape patcher (NO counters/side tables; PMU + FULL clean).

Modes on span store sites only (17 sites):
  lo   : if (i != span_lo || tbl[slot] != val) tbl[slot] = val;
  full : if (tbl[slot] != val) tbl[slot] = val;
Usage: mk_fuse.py enc_tip.c enc_fuse_lo.c lo
"""
import re
import sys

SRC, DST, MODE = sys.argv[1], sys.argv[2], sys.argv[3]
assert MODE in ('lo', 'full')

SPAN = [13149, 13155, 13160, 13202, 13203, 13207, 13216, 13221, 13225,
        13257, 13259, 13261, 13268, 13270, 13276, 13278, 13283]

with open(SRC) as f:
    lines = f.read().split('\n')

pat = re.compile(r'^(\s*)(big|small)\[(.+)\] = (\(uint32_t\)[A-Za-z0-9_]+);$')
n = 0
for ln in SPAN:
    idx = ln - 1
    m = pat.match(lines[idx])
    assert m, f'site @{ln} no match: {lines[idx]!r}'
    ind, tbl, slot, val = m.groups()
    if MODE == 'lo':
        lines[idx] = (f'{ind}if (i != span_lo || {tbl}[{slot}] != {val}) '
                      f'{tbl}[{slot}] = {val};')
    else:
        lines[idx] = (f'{ind}if ({tbl}[{slot}] != {val}) {tbl}[{slot}] = {val};')
    n += 1

print(f'fuse-{MODE}: patched {n} span sites')
with open(DST, 'w') as f:
    f.write('\n'.join(lines))
