#!/usr/bin/env python3
"""R13 ENRICH: regen every gap>=3 cell (R12 census + R13 big census) and
store sym-side parse (symlens, vals, mlens, lanes, ib) for SYM/DEAL/FRAME
legs. Regen replicates each census's exact rng sequence; subprocess only
on wanted inputs.
Output: r13work/g3enrich.pkl (list of dicts, base fields + sym-side)."""
import subprocess, sys, os, random, pickle
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r8walk import split_blocks, huf_table
from r8fit import mfreq_of

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/'
PR = ROOT + 'tmp/portrepo/'
W12 = ROOT + 'tmp/encbatt/r12work/'
W = ROOT + 'tmp/encbatt/r13work/'
os.makedirs(W, exist_ok=True)

def gen_alpha(rng, size, k):
    alpha = bytes(rng.randrange(256) for _ in range(k))
    return bytes(rng.choice(alpha) for _ in range(size))

# (tag, pickle, seed-range, sizes, ks)
R12_SIZES = [64, 100, 127, 128, 129, 255, 256, 257, 511, 512, 513,
             1000, 1024, 1025, 2048, 4095, 4096, 4097, 9999]
R12_KS = [2, 4, 16, 256]
R13_SIZES = [1000, 1024, 1025, 2048, 4095, 4096, 4097, 9999, 20000]
R13_KS = [4, 16, 256]

plans = [
    ('r12', W12 + 'gap3census.pkl', range(117, 197), R12_SIZES, R12_KS),
    ('r13big', W + 'gap3big.pkl', range(197, 277), R13_SIZES, R13_KS),
]

out = []
for tag, pkl, seeds, sizes, ks in plans:
    recs = pickle.load(open(pkl, 'rb'))
    g3 = [r for r in recs if r['gap45'] >= 3]
    want = {}
    for r in g3:
        want.setdefault((r['seed'], r['size'], r['k']), []).append(r)
    n_hit = 0
    for seed in sorted(set(r['seed'] for r in g3)):
        rng = random.Random(1000000 + seed)
        for size in sizes:
            for k in ks:
                data = gen_alpha(rng, size, k)
                if (seed, size, k) not in want:
                    continue
                po = subprocess.run([PR + 'oracle_probe', 'enc', 'e00'],
                                    input=data, capture_output=True)
                try:
                    blks, _ = split_blocks(po.stdout)
                except Exception:
                    continue
                for r in want[(seed, size, k)]:
                    try:
                        t = huf_table(po.stdout, blks[r['blk']])
                    except Exception:
                        continue
                    mf = mfreq_of(t['symlens'])
                    assert mf == r['mf'], (tag, seed, size, k)
                    n_hit += 1
                    out.append({
                        'leg': tag, 'seed': seed, 'size': size, 'k': k,
                        'blk': r['blk'], 'bs': r['bs'], 'nz': r['nz'],
                        'M': r['M'], 'oqm': r['oqm'], 'pqm': r['pqm'],
                        'gap45': r['gap45'], 'mf': r['mf'], 'u': r['u'],
                        'maxmf': r['maxmf'],
                        'symlens': list(t['symlens']), 'vals': list(t['vals']),
                        'mlens': list(t['mlens']), 'lanes': list(t['lanes']),
                        'ib': t['ib']})
    print(f'{tag}: g3={len(g3)} enriched={n_hit}', flush=True)

pickle.dump(out, open(W + 'g3enrich.pkl', 'wb'))
dn = sum(1 for r in out if r['oqm'] == 4)
print(f'total={len(out)} DN={dn} UP={len(out)-dn}')
