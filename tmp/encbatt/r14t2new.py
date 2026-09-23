#!/usr/bin/env python3
"""R14 T2-NEW (BOUNDED, new ideas): (1) bigger nonfirst census (fresh seeds
340..399, multi-block sizes) for prev-conditioned splits with adequate n;
(2) NEW: frame-position effect — first-in-multi vs single-HUF rule-miss
rates (distinct from R13 sequential prev-dependence).
Output: stdout + r14work/t2new.pkl"""
import subprocess, sys, os, random, pickle
from collections import Counter
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r8walk import split_blocks, huf_table
from r9pm import PM, mk_cmp
from r8fit import mfreq_of

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/'
PR = ROOT + 'tmp/portrepo/'
W = ROOT + 'tmp/encbatt/r14work/'
os.makedirs(W, exist_ok=True)
new_cmp = mk_cmp(None, 'insert')

def gen_alpha(rng, size, k):
    alpha = bytes(rng.randrange(256) for _ in range(k))
    return bytes(rng.choice(alpha) for _ in range(size))

SIZES = [4097, 9999, 20000, 65536]
recs, n_in, n_multi, n_single = [], 0, 0, 0
for seed in range(340, 400):
    rng = random.Random(1000000 + seed)
    for size in SIZES:
        data = gen_alpha(rng, size, 256)
        n_in += 1
        try:
            po = subprocess.run([PR + 'oracle_probe', 'enc', 'e00'],
                                input=data, capture_output=True)
            oblks, _ = split_blocks(po.stdout)
        except Exception:
            continue
        hufs = [(bi, b) for bi, b in enumerate(oblks)
                if b['tag'] == 'COMP' and b.get('kind') == 'HUF']
        if len(hufs) >= 2:
            n_multi += 1
        elif len(hufs) == 1:
            n_single += 1
        else:
            continue
        prev = None
        for bi, b in hufs:
            try:
                t = huf_table(po.stdout, b)
            except Exception:
                prev = None
                continue
            mf = mfreq_of(t['symlens'])
            ml = {q: PM(mf, 11).solve(q, new_cmp) for q in (4, 5)}
            if ml[4] is None or ml[5] is None or ml[4] == ml[5]:
                prev = None
                continue
            m4 = sum(mf[v] * ml[4][v] for v in range(11))
            m5 = sum(mf[v] * ml[5][v] for v in range(11))
            gap = m4 - m5
            oq = [q for q in (4, 5) if ml[q] == t['mlens']]
            if not oq:
                prev = None
                continue
            oqm = max(oq)
            pred = 5 if (gap >= 3 or (gap == 2 and mf[6] >= 9)) else 4
            recs.append({'seed': seed, 'size': size, 'blk': bi,
                         'first': prev is None, 'multi': len(hufs) >= 2,
                         'gap': gap, 'oqm': oqm, 'prev': prev,
                         'pred': pred, 'mf6': mf[6]})
            prev = oqm
print(f'inputs={n_in} multi-frames={n_multi} single-frames={n_single} '
      f'nonconv-blocks={len(recs)}')
later = [r for r in recs if not r['first']]
print(f'nonfirst blocks={len(later)}')
tab = Counter((r['prev'], r['oqm']) for r in later)
print('2x2 (prev,oqm) nonfirst:', dict(sorted(tab.items())))
if later:
    for pv in (4, 5):
        rows = [r for r in later if r['prev'] == pv]
        if rows:
            miss = sum(1 for r in rows if r['oqm'] != r['pred'])
            up = sum(1 for r in rows if r['oqm'] == 5)
            print(f'prev={pv}: n={len(rows)} oqmUP={up} rule-miss={miss}')
            for r in rows:
                if r['oqm'] != r['pred']:
                    print(f"  MISS seed={r['seed']} n={r['size']} "
                          f"blk={r['blk']} gap={r['gap']} oqm={r['oqm']}")
# frame-position effect
for tag, sub in (('single-frame', [r for r in recs if not r['multi']]),
                 ('first-in-multi', [r for r in recs
                                     if r['multi'] and r['first']])):
    if sub:
        miss = sum(1 for r in sub if r['oqm'] != r['pred'])
        print(f'{tag}: n={len(sub)} rule-miss={miss} '
              f'rate={miss/len(sub):.3f}')
pickle.dump(recs, open(W + 't2new.pkl', 'wb'))
