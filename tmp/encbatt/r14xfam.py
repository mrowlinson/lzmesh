#!/usr/bin/env python3
"""R14 XFAM: cross-family census for gap>=3 oracle-DN beyond alphabet gen.
Families: zipf (skewed s=1.2 over 256), mix90 (90% hot symbol + 10% u256),
runs (runs len1..8 over k=32 alpha). Fresh seeds 300..339, sizes
1000/4097/9999. Same nonconv-4v5-gap schema as R13 big census.
Output: stdout + r14work/xfam.pkl"""
import subprocess, sys, os, random, pickle
from collections import Counter
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/tests/battery')
from r8walk import split_blocks, huf_table
from r9pm import PM, mk_cmp
from r8fit import mfreq_of

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/'
PR = ROOT + 'tmp/portrepo/'
W = ROOT + 'tmp/encbatt/r14work/'
os.makedirs(W, exist_ok=True)
new_cmp = mk_cmp(None, 'insert')

def run_cli(prog, data):
    p = subprocess.run([PR + prog, 'enc', 'e00'], input=data,
                       capture_output=True)
    return p.stdout

def gen_zipf(rng, size):
    w = [1.0 / (i + 1) ** 1.2 for i in range(256)]
    tot = sum(w)
    cum = []
    s = 0.0
    for x in w:
        s += x / tot
        cum.append(s)
    out = bytearray()
    for _ in range(size):
        u = rng.random()
        lo, hi = 0, 255
        while lo < hi:
            mid = (lo + hi) // 2
            if cum[mid] < u:
                lo = mid + 1
            else:
                hi = mid
        out.append(lo)
    return bytes(out)

def gen_mix90(rng, size):
    hot = rng.randrange(256)
    return bytes(hot if rng.random() < 0.9 else rng.randrange(256)
                 for _ in range(size))

def gen_runs(rng, size):
    alpha = bytes(rng.randrange(256) for _ in range(32))
    out = bytearray()
    while len(out) < size:
        c = rng.choice(alpha)
        out.extend([c] * rng.randint(1, 8))
    return bytes(out[:size])

GENS = {'zipf': gen_zipf, 'mix90': gen_mix90, 'runs': gen_runs}
SIZES = [1000, 4097, 9999]

recs = []
n_in = 0
for seed in range(300, 340):
    rng = random.Random(2000000 + seed)
    for size in SIZES:
        for fam, g in GENS.items():
            data = g(rng, size)
            n_in += 1
            try:
                ob = run_cli('oracle_probe', data)
                pb = run_cli('port_cli', data)
                oblks, _ = split_blocks(ob)
                pblks, _ = split_blocks(pb)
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
                recs.append({'leg': 'r14xfam', 'fam': fam, 'seed': seed,
                             'size': size, 'blk': bi, 'bs': b['ds'],
                             'nz': nz, 'oqm': oqm, 'pqm': pqm,
                             'gap45': gap45, 'mf': mf, 'u': sum(mf),
                             'maxmf': max(mf)})
    if (seed - 300 + 1) % 10 == 0:
        print(f'seed {seed} nonconv={len(recs)}', flush=True)

pickle.dump(recs, open(W + 'xfam.pkl', 'wb'))
print(f'inputs={n_in} nonconv4v5={len(recs)}')
c = Counter()
for r in recs:
    c[(r['fam'], r['gap45'] >= 3, r['oqm'])] += 1
print('  (fam, gap>=3, oqm):', dict(sorted(c.items())))
for fam in sorted(GENS):
    dn3 = [r for r in recs
           if r['fam'] == fam and r['gap45'] >= 3 and r['oqm'] == 4]
    up3 = [r for r in recs
           if r['fam'] == fam and r['gap45'] >= 3 and r['oqm'] == 5]
    print(f'{fam}: gap>=3 DN4={len(dn3)} UP5={len(up3)}')
    for r in dn3[:15]:
        print(f"  DN seed={r['seed']} n={r['size']} gap={r['gap45']} "
              f"nz={r['nz']} mf={r['mf']} u={r['u']} pqm={r['pqm']}")
