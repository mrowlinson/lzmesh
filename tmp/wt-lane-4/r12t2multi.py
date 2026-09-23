#!/usr/bin/env python3
"""R12 T2-multi (BOUNDED): frame-parse oracle multi-block frames for a layout
signal outside single blocks. Fresh seeds 200..219, alphabet k=256 at sizes
that force multi-COMP oracle frames. Per non-first HUF block: does oqm follow
the single-block rule (gap45>=3 UP / gap2 mf6>=9 / else DN)? Systematic
deviation = layout signal; same-rule = NEGATIVE, accept residue.
Output: stdout + r12t2multi.pkl in wt-lane-4."""
import subprocess, sys, os, random, pickle
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r8walk import split_blocks, huf_table
from r9pm import PM, mk_cmp
from r8fit import mfreq_of

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/'
PR = ROOT + 'tmp/portrepo/'
W = ROOT + 'tmp/wt-lane-4/'
new_cmp = mk_cmp(None, 'insert')

def gen_alpha(rng, size, k):
    alpha = bytes(rng.randrange(256) for _ in range(k))
    return bytes(rng.choice(alpha) for _ in range(size))

SIZES = [4097, 9999, 20000, 65536]
recs, n_in, n_multi = [], 0, 0
for seed in range(200, 220):
    rng = random.Random(1000000 + seed)
    for size in SIZES:
        # advance rng identically to census style (1 draw per size here)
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
        if len(hufs) < 2:
            continue
        n_multi += 1
        for bi, b in hufs:
            try:
                t = huf_table(po.stdout, b)
            except Exception:
                continue
            mf = mfreq_of(t['symlens'])
            ml = {q: PM(mf, 11).solve(q, new_cmp) for q in (4, 5)}
            if ml[4] is None or ml[5] is None or ml[4] == ml[5]:
                continue
            m4 = sum(mf[v] * ml[4][v] for v in range(11))
            m5 = sum(mf[v] * ml[5][v] for v in range(11))
            gap = m4 - m5
            oq = [q for q in (4, 5) if ml[q] == t['mlens']]
            if not oq:
                continue
            oqm = max(oq)
            # single-block rule prediction (FIX-M)
            pred = 5 if (gap >= 3 or (gap == 2 and mf[6] >= 9)) else 4
            recs.append({'seed': seed, 'size': size, 'blk': bi,
                         'first': bi == hufs[0][0], 'gap': gap,
                         'oqm': oqm, 'pred': pred, 'mf6': mf[6]})
print(f'inputs={n_in} multi-HUF-frames={n_multi} blocks={len(recs)}')
first = [r for r in recs if r['first']]
later = [r for r in recs if not r['first']]
for name, rows in (('first', first), ('nonfirst', later)):
    hit = sum(1 for r in rows if r['oqm'] == r['pred'])
    print(f'{name}: n={len(rows)} rule-hit={hit} miss={len(rows)-hit}')
    from collections import Counter
    print(f'  (gap,oqm):', dict(sorted(Counter((r['gap'], r['oqm'])
          for r in rows if r['gap'] >= 0).items())))
    for r in rows:
        if r['oqm'] != r['pred']:
            print(f"  MISS seed={r['seed']} n={r['size']} blk={r['blk']} "
                  f"gap={r['gap']} oqm={r['oqm']} mf6={r['mf6']}")
pickle.dump(recs, open(W + 'r12t2multi.pkl', 'wb'))
