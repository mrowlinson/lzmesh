#!/usr/bin/env python3
"""R14 FORCE: TRUE counterfactual total bytes via force-rung port binaries.
Regen all 220 g3 cells (R12 + R13-big census rng sequences), run oracle /
clean-port / force4 / force5, compare TOTAL output lens. Tests TRUE-bytes
argmin hypothesis: oracle picks rung minimizing total frame bytes.
Dataset: r13work/g3enrich.pkl (keys only; inputs regen).
Output: stdout + r14work/force.pkl"""
import subprocess, sys, os, random, pickle
from collections import Counter
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r8walk import split_blocks, huf_table
from r8fit import mfreq_of

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/'
PR = ROOT + 'tmp/portrepo/'
W13 = ROOT + 'tmp/encbatt/r13work/'
W = ROOT + 'tmp/encbatt/r14work/'
os.makedirs(W, exist_ok=True)

g3 = pickle.load(open(W13 + 'g3enrich.pkl', 'rb'))
print(f'G3 n={len(g3)} DN={sum(1 for r in g3 if r["oqm"]==4)}')

def gen_alpha(rng, size, k):
    alpha = bytes(rng.randrange(256) for _ in range(k))
    return bytes(rng.choice(alpha) for _ in range(size))

R12_SIZES = [64, 100, 127, 128, 129, 255, 256, 257, 511, 512, 513,
             1000, 1024, 1025, 2048, 4095, 4096, 4097, 9999]
R12_KS = [2, 4, 16, 256]
R13_SIZES = [1000, 1024, 1025, 2048, 4095, 4096, 4097, 9999, 20000]
R13_KS = [4, 16, 256]
SEQ = {'r12': (R12_SIZES, R12_KS), 'r13big': (R13_SIZES, R13_KS)}

def run(prog, data):
    p = subprocess.run([prog, 'enc', 'e00'], input=data, capture_output=True)
    return p.stdout

F4 = W + 'port_force4'
F5 = W + 'port_force5'
rows = []
nregen = 0
for r in g3:
    sizes, ks = SEQ[r['leg']]
    rng = random.Random(1000000 + r['seed'])
    data = None
    for size in sizes:
        for k in ks:
            d = gen_alpha(rng, size, k)
            if size == r['size'] and k == r['k']:
                data = d
    assert data is not None
    try:
        ob = run(PR + 'oracle_probe', data)
        pb = run(PR + 'port_cli', data)
        b4 = run(F4, data)
        b5 = run(F5, data)
        oblks, _ = split_blocks(ob)
    except Exception as e:
        print(f'SKIP seed={r["seed"]} n={r["size"]} k={r["k"]}: {e}')
        continue
    # sanity: regen hits same mf
    try:
        t = huf_table(ob, oblks[r['blk']])
        mf = mfreq_of(t['symlens'])
        assert mf == r['mf'], (r['seed'], r['size'], r['k'])
    except Exception as e:
        print(f'MISMATCH seed={r["seed"]} n={r["size"]} k={r["k"]}: {e}')
        continue
    nregen += 1
    rows.append({'seed': r['seed'], 'size': r['size'], 'k': r['k'],
                 'blk': r['blk'], 'oqm': r['oqm'], 'gap45': r['gap45'],
                 'olen': len(ob), 'plen': len(pb),
                 'f4': len(b4), 'f5': len(b5),
                 'f4eq_o': b4 == ob, 'f5eq_o': b5 == ob})
print(f'regen-ok={nregen}/{len(g3)}')
diff = sum(1 for r in rows if r['f4'] != r['f5'])
print(f'force4-vs-force5 differ: {diff}/{len(rows)}')
# TRUE-bytes argmin: pred = argmin(f4,f5); ties?
arg_ok = sum(1 for r in rows
             if (4 if r['f4'] < r['f5'] else (5 if r['f5'] < r['f4'] else 0))
             == r['oqm'])
ties = sum(1 for r in rows if r['f4'] == r['f5'])
print(f'TRUE-argmin correct: {arg_ok}/{len(rows)} (ties={ties})')
for name in ('DN(4)', 'UP(5)'):
    q = 4 if name.startswith('DN') else 5
    sub = [r for r in rows if r['oqm'] == q]
    ok = sum(1 for r in sub
             if (4 if r['f4'] < r['f5'] else (5 if r['f5'] < r['f4'] else 0))
             == q)
    t = sum(1 for r in sub if r['f4'] == r['f5'])
    d = Counter((r['f4'] - r['f5']) for r in sub)
    print(f'  {name}: n={len(sub)} ok={ok} ties={t} f4-f5-dist={dict(sorted(d.items()))}')
# byte-equality with oracle
print('f4==oracle:', sum(1 for r in rows if r['f4eq_o']),
      'f5==oracle:', sum(1 for r in rows if r['f5eq_o']))
# misses detail
for r in rows[:220]:
    pred = 4 if r['f4'] < r['f5'] else (5 if r['f5'] < r['f4'] else 0)
    if pred != r['oqm'] and r['f4'] != r['f5']:
        pass
miss = [r for r in rows if (4 if r['f4'] < r['f5'] else (5 if r['f5'] < r['f4'] else 0)) != r['oqm'] and r['f4'] != r['f5']]
print(f'hard-misses (non-tie): {len(miss)}')
for r in miss[:12]:
    print(f"  MISS seed={r['seed']} n={r['size']} k={r['k']} oracle={r['oqm']} f4={r['f4']} f5={r['f5']} gap={r['gap45']}")
pickle.dump(rows, open(W + 'force.pkl', 'wb'))
