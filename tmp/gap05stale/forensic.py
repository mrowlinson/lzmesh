#!/usr/bin/env python3
"""forensic census over own cell logs. No other inputs."""
import json, glob, collections
cells = []
for p in sorted(glob.glob('logs/cell-*.json')):
    cells.append(json.load(open(p)))
ev = json.load(open('EVENTS.json'))
print("== events ==", len(ev))
print("pad dist", collections.Counter(e['pad'] for e in ev))
print("k dist (events)", sorted(collections.Counter(e['k'] for e in ev).items()))
print("level", collections.Counter(e['level'] for e in ev))
print("corp", collections.Counter(e['corp'] for e in ev))
print("no-footprint events:", sum(1 for e in ev if not any(e['footprint'])))
# all-lane k dist
ak = collections.Counter(); clean_k = collections.Counter(); evk = collections.Counter()
nlane = 0; nclean = 0
for l in cells:
    for b in l.get('blocks', []):
        for ld in b.get('lanes_detail') or []:
            if ld['L'] == 0: continue
            nlane += 1
            ak[ld['k']] += 1
            if ld['event']: evk[ld['k']] += 1
            else: nclean += 1; clean_k[ld['k']] += 1
print("== all nonempty lanes ==", nlane, "clean", nclean)
print("k all", sorted(ak.items()))
print("k clean", sorted(clean_k.items()))
print("k events", sorted(evk.items()))
for k in sorted(ak):
    print(f"  P(event|k={k}) = {evk[k]}/{ak[k]} = {evk[k]/ak[k]:.3f}")
# overshoot dist
ov = collections.Counter()
for l in cells:
    for o in l.get('overshoot', []):
        ov[o] += 1
print("overshoot (due-ds) dist", sorted(ov.items()))
print("replay census", collections.Counter(l.get('replay') for l in cells))
# multibit events
print("== multibit (pad!=1) events ==")
for e in ev:
    if e['pad'] != 1:
        print({k: e[k] for k in ('corp','seed','level','bi','lane','L','C','k','final','pad','blkoff')},
              'modes=', e['modes'], 'counts=', (e['tok'],e['lenc'],e['litc'],e['distc']),
              'fp=', e['footprint'])
# events per block by nhuff
nb = collections.Counter(); nb_ev = collections.Counter()
for l in cells:
    for b in l.get('blocks', []):
        if b.get('tag') != 1 or not str(b.get('decode','')).startswith('ok'): continue
        if b.get('region', 0) == 0: continue
        nh = sum(1 for m in b['modes'] if m == 2)
        nev = sum(1 for ld in b.get('lanes_detail') or [] if ld['event'])
        nb[nh] += 1; nb_ev[(nh, nev)] += 1
print("blocks by nhuff:", sorted(nb.items()))
print("(nhuff,nevents)->nblocks:", sorted(nb_ev.items()))
