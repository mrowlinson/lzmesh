#!/usr/bin/env python3
"""R13 DEAL: vals-deal lane-structure-per-rung features 1D/2D fit.
Per rung q in (4,5): canon re-code of actual vals, deal i%8, per-lane
bit totals, pad waste, lane imbalance, ib/idxsz. Deltas across rungs.
Dataset: r13work/g3enrich.pkl."""
import pickle, sys, math
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r8walk import canon_codes
from r9pm import PM, mk_cmp

W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r13work/'
g3 = pickle.load(open(W + 'g3enrich.pkl', 'rb'))
new_cmp = mk_cmp(None, 'insert')
print(f'G3 n={len(g3)} DN={sum(1 for r in g3 if r["oqm"]==4)}')

def deal(vals, ml):
    codes = {v: c for v, c in canon_codes(ml, 5).items()}
    lb = [0] * 8
    for i, v in enumerate(vals):
        lb[i & 7] += codes[v][1]
    lbx = lb[:]
    lbx[0] += 33 + 32
    lanes = [(b + 7) // 8 for b in lbx]
    mx = max(lanes[:7])
    ib = max(1, mx.bit_length())
    idxsz = max(4, (7 * ib + 12) >> 3)
    pad = sum((-b) % 8 for b in lbx)
    return lbx, lanes, ib, idxsz, pad

def feats(r):
    mf = r['mf']
    ml = {q: PM(mf, 11).solve(q, new_cmp) for q in (4, 5)}
    per = {}
    for q in (4, 5):
        lb, lanes, ib, idxsz, pad = deal(r['vals'], ml[q])
        n = len(lb); mean = sum(lb) / n
        var = sum((x - mean) ** 2 for x in lb) / n
        per[q] = {'lb': lb, 'lanes': lanes, 'ib': ib, 'idxsz': idxsz,
                  'pad': pad,
                  'lbmax': max(lb), 'lbmin': min(lb),
                  'lbspan': max(lb) - min(lb), 'lbstd': math.sqrt(var),
                  'l0frac': lb[0] / sum(lb),
                  'lanesum': sum(lanes),
                  'nmaxlane': sum(1 for x in lanes if x == max(lanes))}
    f = {}
    for q in (4, 5):
        for k in ('lbmax', 'lbmin', 'lbspan', 'lbstd', 'l0frac',
                  'lanesum', 'nmaxlane', 'ib', 'idxsz', 'pad'):
            f[f'q{q}_{k}'] = per[q][k]
    for k in ('lbmax', 'lbmin', 'lbspan', 'lbstd', 'l0frac',
              'lanesum', 'nmaxlane', 'ib', 'idxsz', 'pad'):
        f[f'd_{k}'] = per[4][k] - per[5][k]
    # per-lane bit deltas + lane of max delta
    dl = [per[4]['lb'][k] - per[5]['lb'][k] for k in range(8)]
    for k in range(8):
        f[f'dlane{k}'] = dl[k]
    f['dlmax'] = max(dl); f['dlmin'] = min(dl)
    f['dlspan'] = max(dl) - min(dl)
    f['dlargmax'] = max(range(8), key=lambda k: dl[k])
    # pad-waste argmin vote: which rung wastes fewer pad bits (as feature)
    f['pad_vote4'] = 1 if per[4]['pad'] < per[5]['pad'] else 0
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
for n1 in names:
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

# pad-waste argmin head-to-head (hypothesis, not fit)
ok = sum(1 for r in g3
         if ((4 if r['f']['q4_pad'] < r['f']['q5_pad'] else
              (5 if r['f']['q5_pad'] < r['f']['q4_pad'] else 0)) == r['oqm']))
print(f'pad-waste-argmin correct: {ok}/{len(g3)}')
