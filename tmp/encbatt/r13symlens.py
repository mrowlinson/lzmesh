#!/usr/bin/env python3
"""R13 SYM: sym-side lens features 1D/2D fit, DN(4) vs UP(5) on gap>=3.
Features from symlens + vals distributions (never mf/PM side).
Dataset: r13work/g3enrich.pkl (R12 + R13-big cells)."""
import pickle, math, itertools
from collections import Counter

W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r13work/'
g3 = pickle.load(open(W + 'g3enrich.pkl', 'rb'))
print(f'G3 n={len(g3)} DN={sum(1 for r in g3 if r["oqm"]==4)}')

def entropy(xs):
    c = Counter(xs); n = len(xs)
    return -sum(v / n * math.log2(v / n) for v in c.values())

def feats(r):
    s = r['symlens']; v = r['vals']
    cs, cv = Counter(s), Counter(v)
    ss = sorted(s)
    f = {
        'nsyms': len(s), 'smin': min(s), 'smax': max(s),
        'smean': sum(s) / len(s),
        'svar': sum((x - sum(s) / len(s)) ** 2 for x in s) / len(s),
        'sndist': len(cs), 'sent': entropy(s),
        'smax_minus_min': max(s) - min(s),
        'sfrac_max': cs[max(s)] / len(s),
        'sfrac_min': cs[min(s)] / len(s),
        'sgap_top': ss[-1] - ss[-2] if len(ss) > 1 else 0,
        'nvals': len(v), 'vndist': len(cv), 'vent': entropy(v),
        'vmax': max(v), 'vfrac_top': max(cv.values()) / len(v),
        'v_nsym_ratio': len(v) / max(1, len(s)),
    }
    for t in (1, 2, 4, 8, 16):
        f[f'sgt{t}'] = sum(1 for x in s if x > t)
        f[f'sle{t}'] = sum(1 for x in s if x <= t)
    # vals runs (deal-order structure)
    runs = 1
    for i in range(1, len(v)):
        if v[i] != v[i - 1]:
            runs += 1
    f['vruns'] = runs
    f['vruns_frac'] = runs / len(v)
    # top-2 symlen gap by frequency
    mc = cs.most_common(2)
    f['stop_gap'] = abs(mc[0][0] - mc[1][0]) if len(mc) > 1 else 0
    return f

for r in g3:
    r['f'] = feats(r)
    r['y'] = 1 if r['oqm'] == 5 else 0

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
    for thr in vals:
        for d in ('ge-up', 'ge-dn'):
            best1.append((err1(name, thr, d), name, thr, d))
best1.sort()
print('--- best 1D (err, feat, thr, dir) ---')
for e, n, t, d in best1[:12]:
    print(f'  err={e} {n} >= {t} -> {"UP" if d=="ge-up" else "DN"}')

def err2(n1, t1, d1, n2, t2, d2, op):
    e = 0
    for r in g3:
        a = (r['f'][n1] >= t1) == (d1 == 'ge')
        b = (r['f'][n2] >= t2) == (d2 == 'ge')
        pred = 1 if ((a and b) if op == 'and' else (a or b)) else 0
        e += (pred != r['y'])
    return e

cands = {}
for n in names:
    vals = sorted(set(r['f'][n] for r in g3))
    step = max(1, len(vals) // 12)
    cands[n] = vals[::step]
best2 = []
for i, n1 in enumerate(names):
    for n2 in names:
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
print('--- best 2D (err<8) ---')
for row in best2[:15]:
    print('  err=%d (%s %s %s) %s (%s %s %s) -> UP' % row)
if not best2:
    print('  none <8')
