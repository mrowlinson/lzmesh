#!/usr/bin/env python3
"""R13 GAP3-BIG: bigger census for gap>=3 oracle-DN population.
Fresh seeds 197..276 (out-of-battery, disjoint from R12 117..196 and
R12-T2 200..219 inputs but same gen family -- alphabet sweep with
k=16/4 large-n emphasis per R12 section 7 orders).
Sizes extend to 20000. Records same schema as R12 gap3census.pkl.
Output: r13work/gap3big.pkl"""
import subprocess, sys, os, random
from collections import Counter
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/tests/battery')
from r8walk import split_blocks, huf_table
from r9pm import PM, mk_cmp
from r8fit import mfreq_of

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/'
PR = ROOT + 'tmp/portrepo/'
W = ROOT + 'tmp/encbatt/r13work/'
os.makedirs(W, exist_ok=True)
new_cmp = mk_cmp(None, 'insert')

def w23(nsym, maxlen):
    v = nsym & 0xFFFFFFFF; n = 0; M = 0xFFFFFFFF
    if (v & 0xFFFF0000) == 0: n += 16; v = (v << 16) & M
    if (v & 0xFF000000) == 0: n += 8; v = (v << 8) & M
    if (v & 0xF0000000) == 0: n += 4; v = (v << 4) & M
    if (v & 0xC0000000) == 0: n += 2; v = (v << 2) & M
    if (v & 0x80000000) == 0: n += 1
    w = 34 - n
    return w if w < maxlen else maxlen

def run_cli(prog, data):
    p = subprocess.run([PR + prog, 'enc', 'e00'], input=data,
                       capture_output=True)
    return p.stdout

def gen_alpha(rng, size, k):
    alpha = bytes(rng.randrange(256) for _ in range(k))
    return bytes(rng.choice(alpha) for _ in range(size))

SIZES = [1000, 1024, 1025, 2048, 4095, 4096, 4097, 9999, 20000]
KS = [4, 16, 256]

recs = []
n_in = 0
for seed in range(197, 277):
    rng = random.Random(1000000 + seed)
    for size in SIZES:
        for k in KS:
            data = gen_alpha(rng, size, k)
            n_in += 1
            try:
                ob = run_cli('oracle_probe', data)
                pb = run_cli('port_cli', data)
                oblks, oend = split_blocks(ob)
                pblks, pend = split_blocks(pb)
            except Exception:
                continue
            for bi, b in enumerate(oblks):
                if b['tag'] != 'COMP' or b.get('kind') != 'HUF':
                    continue
                try:
                    t = huf_table(ob, b)
                except Exception:
                    continue
                mf = mfreq_of(t['symlens'])
                nz = sum(1 for x in mf if x)
                ml = {}
                for q in (3, 4, 5):
                    ml[q] = PM(mf, 11).solve(q, new_cmp)
                if ml[4] is None or ml[5] is None or ml[4] == ml[5]:
                    continue
                m4 = sum(mf[v] * ml[4][v] for v in range(11))
                m5 = sum(mf[v] * ml[5][v] for v in range(11))
                gap45 = m4 - m5
                oq = [q for q in (3, 4, 5) if ml[q] == t['mlens']]
                if not oq:
                    continue
                oqm = max(oq)
                pqm = None
                if bi < len(pblks) and pblks[bi].get('kind') == 'HUF':
                    try:
                        pt = huf_table(pb, pblks[bi])
                        pq = [q for q in (3, 4, 5) if ml[q] == pt['mlens']]
                        pqm = max(pq) if pq else None
                    except Exception:
                        pass
                umaxm = max(ml[5])
                M = min(w23(nz, 5), umaxm)
                recs.append({'leg': 'r13big', 'seed': seed, 'size': size,
                             'k': k, 'blk': bi, 'bs': b['ds'], 'nz': nz,
                             'M': M, 'oqm': oqm, 'pqm': pqm, 'gap45': gap45,
                             'mf': mf, 'u': sum(mf), 'maxmf': max(mf)})
    if (seed - 197 + 1) % 10 == 0:
        print(f'seed {seed} nonconv={len(recs)}', flush=True)

import pickle
pickle.dump(recs, open(W + 'gap3big.pkl', 'wb'))
print(f'inputs={n_in} nonconv4v5={len(recs)}')
c = Counter()
for r in recs:
    c[(r['gap45'] >= 3, r['oqm'])] += 1
print('  (gap>=3, oqm):', dict(c))
dn3 = [r for r in recs if r['gap45'] >= 3 and r['oqm'] == 4]
up3 = [r for r in recs if r['gap45'] >= 3 and r['oqm'] == 5]
print(f'gap>=3: DN4={len(dn3)} UP5={len(up3)}')
for r in dn3[:40]:
    print(f"  DN seed={r['seed']} n={r['size']} k={r['k']} gap={r['gap45']} "
          f"nz={r['nz']} M={r['M']} mf={r['mf']} u={r['u']} pqm={r['pqm']}")
gc = Counter((r['gap45'], r['oqm']) for r in recs if r['gap45'] >= 0)
print('  (gap,oqm) gap>=0:', dict(sorted(gc.items())))
kc = Counter((r['k'], r['oqm']) for r in recs if r['gap45'] >= 3)
print('  (k,oqm) gap>=3:', dict(sorted(kc.items())))
