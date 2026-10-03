#!/usr/bin/env python3
"""r19memo PMU tables: cells.csv -> per-rep medians + SEP/ovl deltas (r18 style)."""
import csv
import sys
from collections import defaultdict

CELLS = '/Volumes/NVME/lzmesh-cleanroom/waves/r19-memo/pmu/cells.csv'
REPS = 500


def rng(a, b):
    lo, hi = (a, b) if a <= b else (b, a)
    return lo, hi


def sep(r1, r2, b1, b2):
    (lo1, hi1), (lo2, hi2) = rng(r1, r2), rng(b1, b2)
    return 'SEP' if (hi1 < lo2 or hi2 < lo1) else 'ovl'


def spr(a, b):
    m = (a + b) / 2
    return 100.0 * abs(a - b) / m if m else 0.0


rows = defaultdict(dict)  # (cell,mode,var,metric) -> {r1,r2}
with open(CELLS) as f:
    for r in csv.DictReader(f):
        tag = r['tag']
        if not tag.startswith('q-'):
            continue
        _, cell, mode, var, rep = tag.split('-')
        key = (cell, mode, var, r['metric'])
        rows[key][rep] = float(r['sum']) / REPS

for cell in ('tL9', 'mL9'):
    for mode in ('branch', 'l1d'):
        mets = sorted({k[3] for k in rows if k[0] == cell and k[1] == mode
                       and 'cycle' not in k[3]})
        print(f'=== {cell} {mode} per-rep n=500 base=tip ===')
        for met in mets:
            b = rows.get((cell, mode, 'tip', met), {})
            if 'r1' not in b:
                continue
            base = (b['r1'] + b['r2']) / 2
            line = f'{met}: base={base:,.0f} (spr {spr(b["r1"], b["r2"]):.2f}%)'
            for var in ('lo', 'full'):
                v = rows.get((cell, mode, var, met), {})
                if 'r1' not in v:
                    line += f' | {var}=PENDING'
                    continue
                m = (v['r1'] + v['r2']) / 2
                d = 100.0 * (m - base) / base if base else 0.0
                line += (f' | {var}={m:,.0f} ({d:+.2f}%,'
                         f'{sep(v["r1"], v["r2"], b["r1"], b["r2"])}'
                         f',s{spr(v["r1"], v["r2"]):.1f})')
            print(line)
        print()
