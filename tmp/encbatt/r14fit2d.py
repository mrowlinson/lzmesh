#!/usr/bin/env python3
"""R14 FIT2D: EXHAUSTIVE 2D threshold fit on combined 47 feats (sym 30 +
mf/gap/meta 17), same <8 land-bar criterion as R12/R13. Complements greedy
3D (r14fit3d.py). Dataset: r13work/g3enrich.pkl. Output: stdout."""
import pickle, math
from collections import Counter

W13 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r13work/'
g3 = pickle.load(open(W13 + 'g3enrich.pkl', 'rb'))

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
    runs = 1
    for i in range(1, len(v)):
        if v[i] != v[i - 1]:
            runs += 1
    f['vruns'] = runs
    f['vruns_frac'] = runs / len(v)
    mc = cs.most_common(2)
    f['stop_gap'] = abs(mc[0][0] - mc[1][0]) if len(mc) > 1 else 0
    mf = r['mf']
    for i, x in enumerate(mf):
        f[f'mf{i}'] = x
    f['nz'] = r['nz']; f['M'] = r['M']; f['gap45'] = r['gap45']
    f['u'] = r['u']; f['maxmf'] = r['maxmf']; f['bs'] = r['bs']
    return f

for r in g3:
    r['f'] = feats(r)
    r['y'] = 1 if r['oqm'] == 5 else 0
names = sorted(g3[0]['f'].keys())
print(f'n={len(g3)} features={len(names)}', flush=True)

F = [[r['f'][n] for r in g3] for n in names]
Y = [r['y'] for r in g3]
N = len(g3)

cands = {}
for j, n in enumerate(names):
    vals = sorted(set(F[j]))
    step = max(1, len(vals) // 12)
    cands[n] = vals[::step]

def err2(j1, t1, d1, j2, t2, d2, op):
    e = 0
    c1, c2 = F[j1], F[j2]
    for i in range(N):
        a = (c1[i] >= t1) == d1
        b = (c2[i] >= t2) == d2
        pred = 1 if ((a and b) if op else (a or b)) else 0
        e += (pred != Y[i])
    return e

best = []
glob = None
npair = 0
for i1, n1 in enumerate(names):
    for n2 in names:
        if n1 >= n2:
            continue
        i2 = names.index(n2)
        npair += 1
        for t1 in cands[n1]:
            for t2 in cands[n2]:
                for d1 in (True, False):
                    for d2 in (True, False):
                        for op in (True, False):
                            e = err2(i1, t1, d1, i2, t2, d2, op)
                            if glob is None or e < glob[0]:
                                glob = (e, n1, t1, d1, n2, t2, d2, op)
                            if e < 8:
                                best.append((e, n1, t1, d1, n2, t2, d2, op))
    print(f'done {n1} ({i1+1}/{len(names)}) glob-best={glob[0]}', flush=True)
print(f'pairs={npair}')
print('global best 2D: err=%d (%s>=%s %s) %s (%s>=%s %s)' % glob)
best.sort()
print(f'combos err<8: {len(best)}')
for row in best[:15]:
    print('  err=%d (%s %s %s) %s (%s %s %s)' % row)
