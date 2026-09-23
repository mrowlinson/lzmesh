#!/usr/bin/env python3
"""R11 T2c: exhaustive 1D/2D separator search on lane features (355 cells)."""
import pickle, itertools

W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r11work/'
recs = pickle.load(open(W + 't2lane.pkl', 'rb'))

def feats(r):
    u, d = r['up'], r['dn']
    f = {}
    f['dgap'] = d['data'] - u['data']
    f['cgap'] = d['ctot'] - u['ctot']
    f['tgap'] = d['tot'] - u['tot']
    f['maxbgap'] = max(d['laneb']) - max(u['laneb'])
    f['idxgap'] = d['idxsz'] - u['idxsz']
    f['qmU'] = u['qm']; f['qmD'] = d['qm']
    f['nzU'] = u['nz']; f['nzD'] = d['nz']
    f['usedU'] = u['used']; f['usedD'] = d['used']
    f['spreadU'] = max(u['bitc']) - min(u['bitc'])
    f['spreadD'] = max(d['bitc']) - min(d['bitc'])
    f['spreadgap'] = f['spreadD'] - f['spreadU']
    f['n2'] = r['n2']
    f['L'] = r['L']; f['bs'] = r['bs']
    f['gap'] = r['gap']
    for k in range(8):
        f[f'b{k}gap'] = d['bitc'][k] - u['bitc'][k]
        f[f'l{k}gap'] = d['laneb'][k] - u['laneb'][k]
    return f

for r in recs:
    r['f'] = feats(r)
Y = [r['oq'] == 'U' for r in recs]
names = sorted(recs[0]['f'].keys())

def err1(fn, t, sense):
    e = 0
    for r, y in zip(recs, Y):
        v = r['f'][fn]
        p = (v >= t) if sense == 'ge' else (v <= t)
        e += (p != y)
    return e

best = []
for fn in names:
    vals = sorted(set(r['f'][fn] for r in recs))
    for t in vals:
        for sense in ('ge', 'le'):
            e = err1(fn, t, sense)
            best.append((e, fn, sense, t))
best.sort()
print('top-1D:')
for e, fn, s, t in best[:12]:
    print(f'  err={e} {fn} {s} {t}')

# 2D AND-pairs on stump outputs (limit: top-20 1D features x thresholds)
topf = list(dict.fromkeys(fn for _, fn, _, _ in best[:40]))
print('2D over', len(topf), 'features')
cands = []
for fn in topf:
    vals = sorted(set(r['f'][fn] for r in recs))
    step = max(1, len(vals) // 12)
    for t in vals[::step]:
        for sense in ('ge', 'le'):
            cands.append((fn, sense, t))
print('stumps:', len(cands))
pairs = []
for i in range(len(cands)):
    pi = cands[i]
    bi = [((r['f'][pi[0]] >= pi[2]) if pi[1] == 'ge' else (r['f'][pi[0]] <= pi[2])) for r in recs]
    for j in range(i + 1, len(cands)):
        pj = cands[j]
        e_and = e_or = 0
        for k, (r, y) in enumerate(zip(recs, Y)):
            v = r['f'][pj[0]]
            bj = (v >= pj[2]) if pj[1] == 'ge' else (v <= pj[2])
            e_and += ((bi[k] and bj) != y)
            e_or += ((bi[k] or bj) != y)
        pairs.append((e_and, 'AND', pi, pj))
        pairs.append((e_or, 'OR', pi, pj))
pairs.sort()
print('top-2D:')
for e, op, pi, pj in pairs[:12]:
    print(f'  err={e} {op} {pi} {pj}')
