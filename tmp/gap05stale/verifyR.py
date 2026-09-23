#!/usr/bin/env python3
"""verify R*: bitC==1 <=> lane assigned >=1 suffix symbol. Own logs only."""
import json, glob
n_ok = n_bad = 0
bad = []
n_b = 0
b_ok = 0
for p in sorted(glob.glob('logs/cell-*.json')):
    l = json.load(open(p))
    for b in l.get('blocks', []):
        if b.get('tag') != 1 or not b.get('lanes_detail'): continue
        distc = b.get('distc', 0)
        for ld in b['lanes_detail']:
            if ld['L'] == 0 or ld['k'] == 0: continue
            assigned = (distc > 8) or (ld['lane'] < distc)
            bitC = ld['pad'] & 1
            pred = 1 if assigned else 0
            if bitC == pred: n_ok += 1
            else:
                n_bad += 1
                bad.append((l['corp'], l['seed'], l['level'], b.get('bi'), ld['lane'],
                            distc, ld['k'], ld['final'], ld['pad']))
            # B check: bits above bitC
            hi = ld['pad'] >> 1
            if hi != 0:
                n_b += 1
                if l['level'] == 'L00': b_ok += 1
print(f"R* bitC: ok={n_ok} bad={n_bad} total={n_ok+n_bad}")
for x in bad[:20]: print("  BAD:", x)
print(f"B-residual (hi pad bits nonzero): n={n_b} all-L00={b_ok==n_b}")
