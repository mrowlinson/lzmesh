#!/usr/bin/env python3
"""R15 ENRICH: sym-side enrich for 10 new gap>=3-DN cells (7 xfam + 3 t2new)
+ combine with 220 g3 cells -> 230-row set for refit.
Regen replicates xfam (Random(2000000+seed), sizes x zipf/mix90/runs) and
t2new (Random(1000000+seed), sizes x k256) rng sequences.
Output: r15work/g3x.pkl (10 rows) + r15work/g3all.pkl (230 rows)."""
import subprocess, sys, os, random, pickle
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r8walk import split_blocks, huf_table
from r8fit import mfreq_of

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/'
PR = ROOT + 'tmp/portrepo/'
W14 = ROOT + 'tmp/encbatt/r14work/'
W13 = ROOT + 'tmp/encbatt/r13work/'
W = ROOT + 'tmp/encbatt/r15work/'
os.makedirs(W, exist_ok=True)

def gen_alpha(rng, size, k):
    alpha = bytes(rng.randrange(256) for _ in range(k))
    return bytes(rng.choice(alpha) for _ in range(size))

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

xfam = pickle.load(open(W14 + 'xfam.pkl', 'rb'))
t2n = pickle.load(open(W14 + 't2new.pkl', 'rb'))
want_x = [r for r in xfam if r['gap45'] >= 3 and r['oqm'] == 4]
want_t = [r for r in t2n if r['multi'] and r['first'] and r['oqm'] != r['pred']]
print(f'want xfam={len(want_x)} t2new-miss={len(want_t)}')

XFAM_SIZES = [1000, 4097, 9999]
T2_SIZES = [4097, 9999, 20000, 65536]

out = []
for r in want_x:
    rng = random.Random(2000000 + r['seed'])
    for size in XFAM_SIZES:
        dz = gen_zipf(rng, size)
        dm = gen_mix90(rng, size)
        dr = gen_runs(rng, size)
        dd = {'zipf': dz, 'mix90': dm, 'runs': dr}
        if size == r['size']:
            data = dd[r['fam']]
    po = subprocess.run([PR + 'oracle_probe', 'enc', 'e00'],
                        input=data, capture_output=True)
    blks, _ = split_blocks(po.stdout)
    t = huf_table(po.stdout, blks[r['blk']])
    mf = mfreq_of(t['symlens'])
    assert mf == r['mf'], (r['seed'], r['size'], r['fam'])
    out.append({'leg': 'r14xfam', 'seed': r['seed'], 'size': r['size'],
                'k': r['fam'], 'blk': r['blk'], 'bs': r['bs'],
                'nz': r['nz'], 'M': 5, 'oqm': 4, 'pqm': r['pqm'],
                'gap45': r['gap45'], 'mf': mf, 'u': r['u'],
                'maxmf': r['maxmf'], 'symlens': list(t['symlens']),
                'vals': list(t['vals']), 'mlens': list(t['mlens']),
                'lanes': list(t['lanes']), 'ib': t['ib']})
    print(f"xfam ok seed={r['seed']} {r['fam']} n={r['size']} "
          f"gap={r['gap45']}", flush=True)

for r in want_t:
    rng = random.Random(1000000 + r['seed'])
    for size in T2_SIZES:
        d = gen_alpha(rng, size, 256)
        if size == r['size']:
            data = d
    po = subprocess.run([PR + 'oracle_probe', 'enc', 'e00'],
                        input=data, capture_output=True)
    blks, _ = split_blocks(po.stdout)
    t = huf_table(po.stdout, blks[r['blk']])
    mf = mfreq_of(t['symlens'])
    out.append({'leg': 'r14t2new', 'seed': r['seed'], 'size': r['size'],
                'k': 256, 'blk': r['blk'], 'bs': blks[r['blk']]['ds'],
                'nz': sum(1 for x in mf if x), 'M': 5, 'oqm': r['oqm'],
                'pqm': None, 'gap45': r['gap'], 'mf': mf,
                'u': sum(mf), 'maxmf': max(mf),
                'symlens': list(t['symlens']),
                'vals': list(t['vals']), 'mlens': list(t['mlens']),
                'lanes': list(t['lanes']), 'ib': t['ib']})
    print(f"t2new ok seed={r['seed']} n={r['size']} gap={r['gap']}",
          flush=True)

pickle.dump(out, open(W + 'g3x.pkl', 'wb'))
g3 = pickle.load(open(W13 + 'g3enrich.pkl', 'rb'))
both = g3 + out
pickle.dump(both, open(W + 'g3all.pkl', 'wb'))
print(f'g3x={len(out)} g3all={len(both)} '
      f'DN={sum(1 for r in both if r["oqm"]==4)}')
