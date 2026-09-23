#!/usr/bin/env python3
"""R10 T2d: force-rung totGap for ALL nonconv singles; 2D search vs oracle."""
import json, subprocess, sys, pickle
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/tests/battery')
from r9pm import PM, mk_cmp, w23
import battery as B
from collections import Counter

new_cmp = mk_cmp(None, 'insert')
PR = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/'
W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r10work/'
rows = [json.loads(l) for l in open(W + 'e00census.jsonl')]

def run(prog, data):
    p = subprocess.run([prog, 'enc', 'e00'], input=data, capture_output=True)
    return p.stdout

base = []
for r in rows:
    if len(r['oB']) != 1 or len(r['pB']) != 1:
        continue
    o, p = r['oB'][0], r['pB'][0]
    if not o.get('sl') or not p.get('sl') or o['tag'] != 'COMP':
        continue
    f = o['freq']
    pm = PM(f, 256)
    l10 = pm.solve(10, new_cmp)
    if l10 is None:
        continue
    u10 = sum(1 for x in f if x)
    umax = max(l10)
    L = max(2, min(10, min(w23(u10, 10), umax)))
    q0 = PM(f, 256).solve(L - 1, new_cmp)
    q1 = PM(f, 256).solve(L, new_cmp)
    if q0 is None or q1 is None or q0 == q1:
        continue
    oq = q1 == o['sl'] and 'U' or (q0 == o['sl'] and 'D' or '?')
    if oq == '?':
        continue
    dD = sum(f[s] * q0[s] for s in range(256))
    dU = sum(f[s] * q1[s] for s in range(256))
    n2 = sum(1 for x in f if x in (1, 2))
    base.append((r['tag'], o.get('bs'), L, oq, dD - dU, n2, u10, umax))
print(f'nonconv oracle-labeled singles: {len(base)}')
wset = set(t for t, *_ in base)
inp = {}
for seed in range(77):
    for iid, data in B.corpus_for_seed(seed, 'full'):
        if iid in wset:
            inp[iid] = data
recs = []
for j, (tag, bs, L, oq, gap, n2, u10, umax) in enumerate(base):
    data = inp[tag]
    u = run(W + 'port_forceUP', data)
    d = run(W + 'port_forceDOWN', data)
    recs.append({'tag': tag, 'bs': bs, 'L': L, 'oq': oq, 'gap': gap,
                 'n2': n2, 'u10': u10, 'umax': umax,
                 'totU': len(u), 'totD': len(d), 'tgap': len(d) - len(u)})
    if (j + 1) % 100 == 0:
        print(f'{j+1}/{len(base)}', flush=True)
pickle.dump(recs, open(W + 't2tot.pkl', 'wb'))
# focus: gap<=6 region
small = [x for x in recs if x['gap'] <= 6]
print(f'gap<=6: n={len(small)} UP={sum(1 for x in small if x["oq"]=="U")} DN={sum(1 for x in small if x["oq"]=="D")}')
c = Counter((x['oq'], x['tgap']) for x in small)
print(' (oq,tgap):', dict(sorted(c.items())))
# 2D: (tgap, n2), (tgap, gap), (gap, n2) confusion for best single-direction splits
for fn in ['tgap', 'gap', 'n2', 'bs', 'L', 'u10']:
    vals = sorted(set(x[fn] for x in small))
    best = (1e9, None, None)
    for t in vals:
        for sense in ('ge', 'le'):
            err = sum(1 for x in small
                      if ((x[fn] >= t) if sense == 'ge' else (x[fn] <= t)) != (x['oq'] == 'U'))
            if err < best[0]:
                best = (err, sense, t)
    print(f' best-1D {fn}: err={best[0]} {best[1]} {best[2]}')
