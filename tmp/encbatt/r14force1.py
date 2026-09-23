#!/usr/bin/env python3
"""R14 FORCE1: TRUE-argmin restricted to single-HUF-block oracle frames.
Same regen as r14force.py; keeps cells whose oracle output has exactly 1
HUF COMP block (removes multi-block forcing conflation).
Output: stdout (append to force.log)."""
import subprocess, sys, os, random, pickle
from collections import Counter
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r8walk import split_blocks, huf_table
from r8fit import mfreq_of

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/'
PR = ROOT + 'tmp/portrepo/'
W13 = ROOT + 'tmp/encbatt/r13work/'
W = ROOT + 'tmp/encbatt/r14work/'

g3 = pickle.load(open(W13 + 'g3enrich.pkl', 'rb'))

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

rows = []
for r in g3:
    sizes, ks = SEQ[r['leg']]
    rng = random.Random(1000000 + r['seed'])
    for size in sizes:
        for k in ks:
            d = gen_alpha(rng, size, k)
            if size == r['size'] and k == r['k']:
                data = d
    ob = run(PR + 'oracle_probe', data)
    oblks, _ = split_blocks(ob)
    hufs = [b for b in oblks if b['tag'] == 'COMP' and b.get('kind') == 'HUF']
    if len(hufs) != 1:
        continue
    b4 = run(W + 'port_force4', data)
    b5 = run(W + 'port_force5', data)
    rows.append({'oqm': r['oqm'], 'gap45': r['gap45'], 'olen': len(ob),
                 'f4': len(b4), 'f5': len(b5),
                 'f4eq_o': b4 == ob, 'f5eq_o': b5 == ob,
                 'seed': r['seed'], 'size': r['size'], 'k': r['k']})
print(f'single-HUF cells: {len(rows)}/{len(g3)}')
arg_ok = sum(1 for r in rows
             if (4 if r['f4'] < r['f5'] else (5 if r['f5'] < r['f4'] else 0))
             == r['oqm'])
ties = sum(1 for r in rows if r['f4'] == r['f5'])
print(f'TRUE-argmin correct (singles): {arg_ok}/{len(rows)} (ties={ties})')
for q in (4, 5):
    sub = [r for r in rows if r['oqm'] == q]
    ok = sum(1 for r in sub
             if (4 if r['f4'] < r['f5'] else (5 if r['f5'] < r['f4'] else 0))
             == q)
    t = sum(1 for r in sub if r['f4'] == r['f5'])
    d = Counter(r['f4'] - r['f5'] for r in sub)
    print(f'  oqm={q}: n={len(sub)} ok={ok} ties={t} dist={dict(sorted(d.items()))}')
print('f4==oracle:', sum(1 for r in rows if r['f4eq_o']),
      'f5==oracle:', sum(1 for r in rows if r['f5eq_o']))
print('oracle==min(f4,f5):',
      sum(1 for r in rows if r['olen'] == min(r['f4'], r['f5'])),
      'oracle<min:', sum(1 for r in rows if r['olen'] < min(r['f4'], r['f5'])),
      'oracle>min:', sum(1 for r in rows if r['olen'] > min(r['f4'], r['f5'])))
