#!/usr/bin/env python3
"""fit2: P(event) by level/corp/lane/Cmod/last-phase. Own logs only."""
import json, glob, collections
tot = collections.Counter(); ev = collections.Counter()
def bump(key, is_ev):
    tot[key] += 1
    if is_ev: ev[key] += 1
for p in sorted(glob.glob('logs/cell-*.json')):
    l = json.load(open(p))
    for b in l.get('blocks', []):
        if b.get('tag') != 1 or not b.get('lanes_detail'): continue
        snaps = b.get('snaps') or {}
        # per-lane last phase: order si 0..3 x header/packed/symbols, then suf
        order = []
        for si in ('0','1','2','3'):
            if si in snaps:
                for ph, pos in snaps[si]:
                    order.append((f"S{si}-{ph}", pos))
        if 'suf' in snaps: order.append(("SUF", snaps['suf']))
        lastph = {}
        prev = [0]*8
        for name, pos in order:
            for i in range(8):
                if pos[i] > prev[i]: lastph[i] = name
            prev = pos
        for ld in b['lanes_detail']:
            if ld['L'] == 0 or ld['k'] == 0: continue
            e = 1 if ld['event'] else 0
            bump(('level', l['level']), e)
            bump(('corp', l['corp']), e)
            bump(('lane', ld['lane']), e)
            bump(('cmod16', ld['C'] % 16), e)
            bump(('cmod32', ld['C'] % 32), e)
            bump(('lastph', lastph.get(ld['lane'], '?')), e)
            bump(('nhuff', sum(1 for m in b['modes'] if m == 2)), e)
            bump(('ib', b.get('ib')), e)
for grp in ('level','corp','lane','cmod16','cmod32','lastph','nhuff','ib'):
    print(f"== {grp} ==")
    keys = sorted(k for k in tot if k[0] == grp)
    for k in keys:
        print(f"  {k[1]}: {ev[k]}/{tot[k]} = {ev[k]/tot[k]:.3f}")
