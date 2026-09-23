#!/usr/bin/env python3
"""R12 GAP3 fit: exhaustive 1D/2D threshold search DN(4) vs UP(5) on gap>=3.
Features from mf/gap/meta. Reports best 1D, best 2D (AND/OR)."""
import pickle, sys, itertools
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r9pm import PM, mk_cmp

W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r12work/'
recs = pickle.load(open(W + 'gap3census.pkl', 'rb'))
new_cmp = mk_cmp(None, 'insert')
g3 = [r for r in recs if r['gap45'] >= 3]
print(f'G3 n={len(g3)} DN={sum(1 for r in g3 if r["oqm"]==4)}')

def feats(r):
    mf = r['mf']
    ml4 = PM(mf, 11).solve(4, new_cmp)
    ml5 = PM(mf, 11).solve(5, new_cmp)
    m4 = sum(mf[v] * ml4[v] for v in range(11))
    m5 = sum(mf[v] * ml5[v] for v in range(11))
    f = {'gap': r['gap45'], 'm4': m4, 'm5': m5, 'u': r['u'],
         'maxmf': r['maxmf'], 'nz': r['nz'], 'size': r['size'],
         'ml4max': max(ml4), 'ml5max': max(ml5),
         'nchg': sum(1 for v in range(11) if ml4[v] != ml5[v])}
    for v in range(11):
        f[f'mf{v}'] = mf[v]
        f[f'l4_{v}'] = ml4[v]
        f[f'l5_{v}'] = ml5[v]
    f['mfhi'] = mf[8] + mf[9] + mf[10]
    f['mflo'] = mf[0] + mf[5] + mf[6] + mf[7]
    f['topfrac'] = r['maxmf'] / r['u']
    return f

for r in g3:
    r['f'] = feats(r)
    r['y'] = 1 if r['oqm'] == 5 else 0  # 1=UP

names = sorted(g3[0]['f'].keys())
print(f'features={len(names)}')

def err1(name, thr, direction):
    e = 0
    for r in g3:
        pred = 1 if (r['f'][name] >= thr) == (direction == 'ge-up') else 0
        e += (pred != r['y'])
    return e

best1 = []
for name in names:
    vals = sorted(set(r['f'][name] for r in g3))
    for i in range(len(vals)):
        thr = vals[i]
        for d in ('ge-up', 'ge-dn'):
            e = err1(name, thr, d)
            best1.append((e, name, thr, d))
best1.sort()
print('--- best 1D (err, feat, thr, dir) ---')
for e, n, t, d in best1[:12]:
    print(f'  err={e} {n} >= {t} -> {"UP" if d=="ge-up" else "DN"}')

# 2D AND: (f1>=t1) & (f2>=t2) -> UP else DN; and OR variant; both polarities
def err2(n1, t1, d1, n2, t2, d2, op):
    e = 0
    for r in g3:
        a = (r['f'][n1] >= t1) == (d1 == 'ge')
        b = (r['f'][n2] >= t2) == (d2 == 'ge')
        pred = 1 if ((a and b) if op == 'and' else (a or b)) else 0
        e += (pred != r['y'])
    return e

# full 2D over all features (bounded thresholds)
topfeats = names
cands = {}
for n in topfeats:
    vals = sorted(set(r['f'][n] for r in g3))
    # decimate to <=12 thresholds
    step = max(1, len(vals) // 12)
    cands[n] = vals[::step]
best2 = []
for i, n1 in enumerate(topfeats):
    for n2 in topfeats:
        if n1 >= n2:
            continue
        for t1 in cands[n1]:
            for t2 in cands[n2]:
                for d1 in ('ge', 'lt'):
                    for d2 in ('ge', 'lt'):
                        for op in ('and', 'or'):
                            e = err2(n1, t1, d1, n2, t2, d2, op)
                            if e < 8:
                                best2.append((e, n1, t1, d1, n2, t2, d2, op))
best2.sort()
print(f'--- best 2D (err<8) over {topfeats} ---')
for row in best2[:15]:
    print('  err=%d (%s %s %s) %s (%s %s %s) -> UP' % row)
if not best2:
    print('  none <8')
