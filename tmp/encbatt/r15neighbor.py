#!/usr/bin/env python3
"""R15 NEIGHBOR: nearest-UP-neighbor per DN cell on 230 set.
mf-vector L1 distance DN->closest UP; exact mf-shape collisions across
DN/UP (prove mf-insufficiency); gap of closest pairs.
Dataset: r15work/g3all.pkl. Output: stdout."""
import pickle
from collections import Counter

W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r15work/'
g = pickle.load(open(W + 'g3all.pkl', 'rb'))
dn = [r for r in g if r['oqm'] == 4]
up = [r for r in g if r['oqm'] == 5]
print(f'n={len(g)} DN={len(dn)} UP={len(up)}')

def l1(a, b):
    return sum(abs(x - y) for x, y in zip(a, b))

# exact mf collisions DN vs UP
dm = {}
for r in dn:
    dm.setdefault(tuple(r['mf']), []).append(r)
um = {}
for r in up:
    um.setdefault(tuple(r['mf']), []).append(r)
coll = [k for k in dm if k in um]
print(f'exact-mf DN/UP collisions: {len(coll)} shapes')
for k in coll[:8]:
    print(f'  mf={list(k)} DN={len(dm[k])} UP={len(um[k])}')

dists = []
for r in dn:
    best = min(l1(r['mf'], u['mf']) for u in up)
    dists.append(best)
dists.sort()
print(f'DN->nearest-UP L1: min={dists[0]} median={dists[len(dists)//2]} '
      f'max={dists[-1]}')
print('dist hist:', dict(sorted(Counter(dists).items())))
print(f'zero-dist DN (exact UP twin): {sum(1 for d in dists if d==0)}')
print(f'dist<=4 DN: {sum(1 for d in dists if d<=4)}')
# closest pairs detail
pairs = []
for r in dn:
    u = min(up, key=lambda u: l1(r['mf'], u['mf']))
    pairs.append((l1(r['mf'], u['mf']), r, u))
pairs.sort(key=lambda t: t[0])
for d, r, u in pairs[:10]:
    print(f'  d={d} DN({r["leg"]},{r["seed"]},{r["size"]},gap{r["gap45"]},'
          f'mf{r["mf"]}) UP({u["leg"]},{u["seed"]},{u["size"]},'
          f'gap{u["gap45"]},mf{u["mf"]})')
