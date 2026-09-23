#!/usr/bin/env python3
"""R15 BFLIP: what distinguishes flipped (DN->UP) vs stayed (DN) variants?
Per base cell: 1D-best split + mean-feature deltas over mf0..10/gap/nz.
Dataset: r15work/boundary.pkl. Output: stdout."""
import pickle
from collections import Counter

W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r15work/'
allrows = pickle.load(open(W + 'boundary.pkl', 'rb'))

for tag, rows in allrows:
    dn = [r for r in rows if r['oqm'] == 4]
    up = [r for r in rows if r['oqm'] == 5]
    print(f'{tag}: n={len(rows)} stayed-DN={len(dn)} flipped-UP={len(up)}')
    if not dn or not up:
        print('  skip (one-sided)')
        continue
    feats = [f'mf{i}' for i in range(11)] + ['gap', 'nz']
    F = {}
    for r in rows:
        for i in range(11):
            F.setdefault(f'mf{i}', []).append(r['mf'][i])
        F.setdefault('gap', []).append(r['gap'])
        F.setdefault('nz', []).append(r['nz'])
    Y = [1 if r['oqm'] == 5 else 0 for r in rows]
    # mean deltas
    print('  meanDn->meanUp:',
          ' '.join(f'{f}:{sum(F[f][i] for i,r in enumerate(rows) if r["oqm"]==4)/len(dn):.1f}->{sum(F[f][i] for i,r in enumerate(rows) if r["oqm"]==5)/len(up):.1f}'
                    for f in feats))
    # 1D best
    best = []
    for f in feats:
        vals = sorted(set(F[f]))
        for t in vals:
            for d in (0, 1):
                e = sum(1 for i in range(len(rows))
                        if ((F[f][i] >= t) == bool(d)) != bool(Y[i]))
                best.append((e, f, t, d))
    best.sort()
    print('  best1D flips-split:')
    for e, f, t, d in best[:6]:
        print(f'    err={e}/{len(rows)} {f} >= {t} -> '
              f'{"UP" if d else "DN"}')
