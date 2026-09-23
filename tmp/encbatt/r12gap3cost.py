#!/usr/bin/env python3
"""R12 GAP3 cost: counterfactual table-cost replica per qm rung.
Table bytes(q) = sum(ceil(lanebits_k/8)) + idxsz(ib_q), vals re-coded
with ml_q canon codes, dealt i%8; lane0 += 33 meta + 32 bitmap bits.
1) validate replica on actual rung (lanes+ib exact); 2) test argmin vs oracle."""
import pickle, sys, subprocess, random
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r8walk import split_blocks, huf_table, canon_codes
from r9pm import PM, mk_cmp
from r8fit import mfreq_of
from collections import Counter

W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r12work/'
recs = pickle.load(open(W + 'gap3census.pkl', 'rb'))
new_cmp = mk_cmp(None, 'insert')
PR = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/'

def gen_alpha(rng, size, k):
    alpha = bytes(rng.randrange(256) for _ in range(k))
    return bytes(rng.choice(alpha) for _ in range(size))

SIZES = [64, 100, 127, 128, 129, 255, 256, 257, 511, 512, 513,
         1000, 1024, 1025, 2048, 4095, 4096, 4097, 9999]
KS = [2, 4, 16, 256]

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
    return sum(lanes) + idxsz, lanes, ib

g3 = [r for r in recs if r['gap45'] >= 3]
want = {(r['seed'], r['size'], r['k']): r for r in g3}
rep_ok = 0; rep_bad = []
argmin_ok = 0; argmin_bad = []; ties = Counter()
for seed in sorted(set(r['seed'] for r in g3)):
    rng = random.Random(1000000 + seed)
    for size in SIZES:
        for k in KS:
            data = gen_alpha(rng, size, k)
            if (seed, size, k) not in want:
                continue
            r = want[(seed, size, k)]
            po = subprocess.run([PR + 'oracle_probe', 'enc', 'e00'],
                                input=data, capture_output=True)
            ob = po.stdout
            blks, _ = split_blocks(ob)
            t = huf_table(ob, blks[r['blk']])
            mf = mfreq_of(t['symlens'])
            assert mf == r['mf']
            ml = {q: PM(mf, 11).solve(q, new_cmp) for q in (4, 5)}
            # 1) replica validation on actual rung
            cost_a, lanes_a, ib_a = table_cost(t['vals'], t['mlens'])
            true_lanes = t['lanes'][:8] if len(t['lanes']) >= 8 else t['lanes']
            if lanes_a == true_lanes and ib_a == t['ib']:
                rep_ok += 1
            else:
                rep_bad.append((seed, size, lanes_a, true_lanes, ib_a, t['ib']))
            # 2) counterfactual
            c4, _, _ = table_cost(t['vals'], ml[4])
            c5, _, _ = table_cost(t['vals'], ml[5])
            pred = 4 if c4 < c5 else (5 if c5 < c4 else 0)
            ties[(c4 - c5)] += 1
            if pred == r['oqm']:
                argmin_ok += 1
            else:
                argmin_bad.append((seed, size, r['oqm'], c4, c5, r['gap45']))
print(f'replica exact: {rep_ok}/{len(g3)}')
for b in rep_bad[:8]:
    print('  REPBAD seed=%s n=%s lanes=%s/%s ib=%s/%s' % b)
print(f'argmin-table-bytes correct: {argmin_ok}/{len(g3)}')
for b in argmin_bad[:20]:
    print('  MISS seed=%s n=%s oracle=%s c4=%s c5=%s gap=%s' % b)
print('c4-c5 dist:', dict(sorted(ties.items())))
