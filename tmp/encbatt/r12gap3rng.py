#!/usr/bin/env python3
"""R12 GAP3 range: bound counterfactual total-table-bytes per rung.
lane_q[k] = ceil((8*L_a[k] - pad_a[k] + d_q[k])/8), pad_a[k] in 0..7,
d_q = vals-bits delta vs actual (exact). Enumerate 2^8 corner combos
per cell (each lane takes min or max feasible bytes); ib/idxsz derived.
Report: cells where sign(c4-c5) is unambiguous, and match vs oracle."""
import pickle, sys, subprocess, random, itertools
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r8walk import split_blocks, huf_table, canon_codes
from r9pm import PM, mk_cmp
from r8fit import mfreq_of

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

def idxsz_of(ib):
    return max(4, (7 * ib + 12) >> 3)

g3 = [r for r in recs if r['gap45'] >= 3]
want = {(r['seed'], r['size'], r['k']): r for r in g3}
unamb = 0; unamb_ok = 0; amb = 0; rows = []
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
            blks, _ = split_blocks(po.stdout)
            t = huf_table(po.stdout, blks[r['blk']])
            mf = mfreq_of(t['symlens'])
            ml = {q: PM(mf, 11).solve(q, new_cmp) for q in (4, 5)}
            ca = {v: c for v, c in canon_codes(t['mlens'], 5).items()}
            La = t['lanes'][:8]
            # per-lane vals-bit deltas for q=4,5 vs actual
            dv = {4: [0]*8, 5: [0]*8}
            cq = {q: {v: c for v, c in canon_codes(ml[q], 5).items()}
                  for q in (4, 5)}
            for i, v in enumerate(t['vals']):
                for q in (4, 5):
                    dv[q][i & 7] += cq[q][v][1] - ca[v][1]
            # feasible lane bytes per rung: pad in 0..7
            feas = {}
            for q in (4, 5):
                per = []
                for kk in range(8):
                    s = set()
                    for pad in range(8):
                        s.add((8*La[kk] - pad + dv[q][kk] + 7)//8)
                    per.append(sorted(s))
                feas[q] = per
            # enumerate corner combos
            signs = set()
            for c4 in itertools.product(*[feas[4][kk] for kk in range(8)]):
                ib4 = max(1, max(c4[:7]).bit_length())
                t4 = sum(c4) + idxsz_of(ib4)
                for c5 in itertools.product(*[feas[5][kk] for kk in range(8)]):
                    ib5 = max(1, max(c5[:7]).bit_length())
                    t5 = sum(c5) + idxsz_of(ib5)
                    d = t4 - t5
                    signs.add(-1 if d < 0 else (1 if d > 0 else 0))
            oqm = r['oqm']
            if len(signs) == 1:
                unamb += 1
                s = next(iter(signs))
                pred = 4 if s < 0 else (5 if s > 0 else 0)
                ok = (pred == oqm)
                unamb_ok += ok
                rows.append((seed, size, oqm, s, ok))
            else:
                amb += 1
                rows.append((seed, size, oqm, sorted(signs), None))
print(f'unambiguous={unamb} amb={amb} unamb_correct={unamb_ok}')
for seed, size, oqm, s, ok in rows:
    if ok is False or ok is None:
        print(f'  seed={seed} n={size} oracle={oqm} sign={s} ok={ok}')
nbad = sum(1 for x in rows if x[4] is False)
print(f'unambiguous misses: {nbad}')
