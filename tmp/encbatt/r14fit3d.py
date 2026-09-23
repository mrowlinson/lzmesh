#!/usr/bin/env python3
"""R14 FIT3D: greedy 1D->2D->3D threshold fit on COMBINED feature set
(sym-side 30 + mf/gap/meta 17) over 220 g3 cells, DN(4) vs UP(5).
Greedy forward selection with AND/OR composition; exhaustive thresholds.
Dataset: r13work/g3enrich.pkl. Output: stdout."""
import pickle, math
from collections import Counter

W13 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r13work/'
g3 = pickle.load(open(W13 + 'g3enrich.pkl', 'rb'))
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
    runs = 1
    for i in range(1, len(v)):
        if v[i] != v[i - 1]:
            runs += 1
    f['vruns'] = runs
    f['vruns_frac'] = runs / len(v)
    mc = cs.most_common(2)
    f['stop_gap'] = abs(mc[0][0] - mc[1][0]) if len(mc) > 1 else 0
    # mf/gap/meta side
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
print(f'features={len(names)}')

def err_of(pred):
    return sum(1 for i, r in enumerate(g3) if pred[i] != r['y'])

# --- 1D exhaustive ---
best1 = None
thrs = {}
for name in names:
    vals = sorted(set(r['f'][name] for r in g3))
    thrs[name] = vals
    for t in vals:
        for d in (0, 1):  # pred UP iff (f>=t)==d
            e = 0
            for r in g3:
                pred = 1 if ((r['f'][name] >= t) == bool(d)) else 0
                e += (pred != r['y'])
            if best1 is None or e < best1[0]:
                best1 = (e, name, t, d)
print(f'best1D: err={best1[0]} {best1[1]} >= {best1[2]} -> '
      f'{"UP" if best1[3] else "DN"}')

def pred1(name, t, d):
    return [1 if ((r['f'][name] >= t) == bool(d)) else 0 for r in g3]

base = pred1(best1[1], best1[2], best1[3])
print(f'greedy err after 1D: {err_of(base)}')

# --- greedy add 2nd and 3rd literal ---
rule = [(best1[1], best1[2], best1[3])]
for step in (2, 3):
    best = None
    for name in names:
        vals = thrs[name]
        stepv = max(1, len(vals) // 24)
        for t in vals[::stepv]:
            for d in (0, 1):
                lit = [1 if ((r['f'][name] >= t) == bool(d)) else 0
                       for r in g3]
                for op in ('and', 'or'):
                    p = [(a and b) if op == 'and' else (a or b)
                         for a, b in zip(base, lit)]
                    e = err_of(p)
                    if best is None or e < best[0]:
                        best = (e, name, t, d, op, p)
    rule.append((best[1], best[2], best[3], best[4]))
    base = best[5]
    print(f'greedy err after {step}D: {best[0]} '
          f'+ {best[4]} ({best[1]} >= {best[2]} -> '
          f'{"UP" if best[3] else "DN"})')
print('final rule:', rule)
# confusion
tp = sum(1 for i, r in enumerate(g3) if base[i] == 1 and r['y'] == 1)
fp = sum(1 for i, r in enumerate(g3) if base[i] == 1 and r['y'] == 0)
fn = sum(1 for i, r in enumerate(g3) if base[i] == 0 and r['y'] == 1)
tn = sum(1 for i, r in enumerate(g3) if base[i] == 0 and r['y'] == 0)
print(f'confusion: TP(UP ok)={tp} FP={fp} FN={fn} TN(DN ok)={tn}')
