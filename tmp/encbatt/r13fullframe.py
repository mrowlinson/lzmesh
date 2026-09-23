#!/usr/bin/env python3
"""R13 FRAME: full-frame (table + data-side) byte totals per rung argmin.
table(q) = validated R12 replica (exact on actual rung); data(q) = m_q
meta-bit total in bytes; total(q) = table(q) + data(q). Variants: exact
bits, +pad waste, data-only baseline (known: gap>=3 always votes 5).
Dataset: r13work/g3enrich.pkl."""
import pickle, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r8walk import canon_codes
from r9pm import PM, mk_cmp
from collections import Counter

W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r13work/'
g3 = pickle.load(open(W + 'g3enrich.pkl', 'rb'))
new_cmp = mk_cmp(None, 'insert')
print(f'G3 n={len(g3)} DN={sum(1 for r in g3 if r["oqm"]==4)}')

def table_cost(vals, ml):
    codes = canon_codes(ml, 5)
    lb = [0] * 8
    for i, v in enumerate(vals):
        lb[i & 7] += codes[v][1]
    lb[0] += 33 + 32
    lanes = [(b + 7) // 8 for b in lb]
    mx = max(lanes[:7])
    ib = max(1, mx.bit_length())
    idxsz = max(4, (7 * ib + 12) >> 3)
    return sum(lanes) + idxsz, sum(lanes), idxsz

rep_ok = 0
res = {'table': 0, 'data': 0, 'total': 0, 'totalbits': 0}
miss = {'table': [], 'data': [], 'total': [], 'totalbits': []}
ties = Counter()
for r in g3:
    mf = r['mf']
    ml = {q: PM(mf, 11).solve(q, new_cmp) for q in (4, 5)}
    m = {q: sum(mf[v] * ml[q][v] for v in range(11)) for q in (4, 5)}
    # replica check on actual rung
    ca, _, _ = table_cost(r['vals'], r['mlens'])
    true_lanes = r['lanes'][:8]
    # recompute actual lanes for exact check
    codes = canon_codes(r['mlens'], 5)
    lb = [0] * 8
    for i, v in enumerate(r['vals']):
        lb[i & 7] += codes[v][1]
    lb[0] += 33 + 32
    lanes = [(b + 7) // 8 for b in lb]
    if lanes == true_lanes:
        rep_ok += 1
    c = {}
    for q in (4, 5):
        c[q], _, _ = table_cost(r['vals'], ml[q])
    tot = {q: c[q] + (m[q] + 7) // 8 for q in (4, 5)}
    totb = {q: c[q] * 8 + m[q] for q in (4, 5)}
    cand = {'table': c, 'data': m, 'total': tot, 'totalbits': totb}
    for name, d in cand.items():
        pred = 4 if d[4] < d[5] else (5 if d[5] < d[4] else 0)
        if pred == r['oqm']:
            res[name] += 1
        else:
            miss[name].append((r['leg'], r['seed'], r['size'], r['k'],
                               r['oqm'], d[4], d[5], r['gap45']))
    ties[(c[4] - c[5], tot[4] - tot[5])] += 1

print(f'table-replica exact lanes: {rep_ok}/{len(g3)}')
for name in ('table', 'data', 'total', 'totalbits'):
    print(f'{name}-argmin correct: {res[name]}/{len(g3)}')
    for b in miss[name][:10]:
        print('  MISS %s seed=%s n=%s k=%s oracle=%s d4=%s d5=%s gap=%s' % b)
print('(c4-c5, tot4-tot5) dist:', dict(sorted(ties.items())))
