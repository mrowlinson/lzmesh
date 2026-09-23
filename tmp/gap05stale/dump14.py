#!/usr/bin/env python3
"""dump interesting lane subsets. Own logs only."""
import json, glob
for p in sorted(glob.glob('logs/cell-*.json')):
    l = json.load(open(p))
    for b in l.get('blocks', []):
        if b.get('tag') != 1 or not b.get('lanes_detail'): continue
        snaps = b.get('snaps') or {}
        order = []
        for si in ('0','1','2','3'):
            if si in snaps:
                for ph, pos in snaps[si]:
                    order.append((f"S{si}-{ph}", pos))
        if 'suf' in snaps: order.append(("SUF", snaps['suf']))
        lastph = {}; prev = [0]*8
        for name, pos in order:
            for i in range(8):
                if pos[i] > prev[i]: lastph[i] = name
            prev = pos
        sufpos = snaps.get('suf')
        for ld in b['lanes_detail']:
            if ld['L'] == 0: continue
            lp = lastph.get(ld['lane'], '?')
            interesting = (lp in ('S2-symbols',) and ld['event']) or \
                          (lp == 'S3-symbols') or (b.get('ib') == 8)
            if not interesting: continue
            # suffix bits consumed on this lane = suf delta from dist-symbols end
            print(f"{l['corp']}-S{l['seed']}-{l['level']} bi={b.get('bi')} lane={ld['lane']} "
                  f"L={ld['L']} C={ld['C']} k={ld['k']} fin={ld['final']} pad={ld['pad']} "
                  f"ev={ld['event']} lastph={lp} ib={b.get('ib')} modes={b.get('modes')} "
                  f"counts={(b.get('tok'),b.get('lenc'),b.get('litc'),b.get('distc'))}")
