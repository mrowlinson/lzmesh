#!/usr/bin/env python3
"""R10 A4b: exhaustive stump search over mfreq+sym features, gap45==2 (102)."""
import json, sys
from collections import Counter
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r9pm import PM, mk_cmp
from r8fit import mfreq_of

new_cmp = mk_cmp(None, 'insert')
W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r10work/e00census.jsonl'

rows = [json.loads(l) for l in open(W)]
samps = []  # (label_up, feats dict, tag)
for r in rows:
    for o, p in zip(r['oB'], r['pB']):
        if not o.get('sl'):
            continue
        mf = mfreq_of(o['sl'])
        ml = {q: PM(mf, 11).solve(q, new_cmp) for q in (3, 4, 5)}
        if any(v is None for v in ml.values()) or ml[4] == ml[5]:
            continue
        m4 = sum(mf[v] * ml[4][v] for v in range(11))
        m5 = sum(mf[v] * ml[5][v] for v in range(11))
        if m4 - m5 != 2:
            continue
        up = (o['ml'] == ml[5])
        if o['ml'] != ml[5] and o['ml'] != ml[4]:
            continue
        f = o['freq']
        u10 = sum(1 for x in f if x)
        nz = sum(1 for x in mf if x)
        feats = {f'mf{i}': mf[i] for i in range(11)}
        feats.update({'u': sum(mf), 'maxmf': max(mf), 'nz': nz,
                      'u10': u10, 'bs': o.get('bs'),
                      'n2': sum(1 for x in f if x in (1, 2)),
                      'umax': max(o['sl']),
                      'tot': sum(f), 'n1': sum(1 for x in f if x == 1)})
        samps.append((up, feats, r['tag']))
print(f'samples={len(samps)} up={sum(1 for s in samps if s[0])}')
ups = [s for s in samps if s[0]]
dns = [s for s in samps if not s[0]]
# single-threshold stumps both directions, zero-error search
names = sorted(ups[0][1].keys())
perfect = []
for nm in names:
    vals = sorted(set(s[1][nm] for s in samps))
    for t in vals:
        # up iff >= t
        err = sum(1 for u, f, _ in samps if (f[nm] >= t) != u)
        if err == 0:
            perfect.append((nm, '>=', t))
        err2 = sum(1 for u, f, _ in samps if (f[nm] <= t) != u)
        if err2 == 0:
            perfect.append((nm, '<=', t))
        err3 = sum(1 for u, f, _ in samps if (f[nm] == t) != u)
        if err3 == 0:
            perfect.append((nm, '==', t))
print(f'perfect single-feature rules: {len(perfect)}')
for r in perfect:
    print('  ', r)
# best imperfect: report top-5 by error
cands = []
for nm in names:
    vals = sorted(set(s[1][nm] for s in samps))
    for t in vals:
        for op in ('>=', '<=', '=='):
            if op == '>=':
                err = sum(1 for u, f, _ in samps if (f[nm] >= t) != u)
            elif op == '<=':
                err = sum(1 for u, f, _ in samps if (f[nm] <= t) != u)
            else:
                err = sum(1 for u, f, _ in samps if (f[nm] == t) != u)
            cands.append((err, nm, op, t))
cands.sort()
print('top imperfect:')
for c in cands[:8]:
    print('  err=%d %s %s %s' % c)
# show UP/DN ranges for mf features
print('--- UP mf rows ---')
for u, f, t in ups:
    print('  ', t, [f[f'mf{i}'] for i in range(11)])
