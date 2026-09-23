#!/usr/bin/env python3
"""R14 OCC: occurrence x codelen per-lane data model + table replica argmin.
Regen g3 cells; scope to single-HUF frames with bs==size (block bytes =
full input). Per rung qm in (4,5): table bits/lane from replica (ml4/ml5
via PM) + data bits/lane from occurrences dealt i&7 with oracle symlens;
round per lane, +idxsz from lane max. Argmin vs oracle; model totals vs
TRUE force-binary totals (validates replica-with-data).
Output: stdout + r14work/occ.pkl"""
import subprocess, sys, os, random, pickle
from collections import Counter
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r8walk import split_blocks, huf_table, canon_codes
from r9pm import PM, mk_cmp
from r8fit import mfreq_of

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/'
PR = ROOT + 'tmp/portrepo/'
W13 = ROOT + 'tmp/encbatt/r13work/'
W = ROOT + 'tmp/encbatt/r14work/'
os.makedirs(W, exist_ok=True)
new_cmp = mk_cmp(None, 'insert')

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

def frame_model(vals, ml, symlens, data):
    codes = canon_codes(ml, 5)
    lb = [0] * 8
    for i, v in enumerate(vals):
        lb[i & 7] += codes[v][1]
    lb[0] += 33 + 32
    db = [0] * 8
    for i, c in enumerate(data):
        db[i & 7] += symlens[c]
    lanes = [(lb[k] + db[k] + 7) // 8 for k in range(8)]
    mx = max(lanes[:7])
    ib = max(1, mx.bit_length())
    idxsz = max(4, (7 * ib + 12) >> 3)
    return sum(lanes) + idxsz, lanes, idxsz

rows = []
nonsingle = nbsmiss = 0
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
    hufs = [(bi, b) for bi, b in enumerate(oblks)
            if b['tag'] == 'COMP' and b.get('kind') == 'HUF']
    if len(hufs) != 1:
        nonsingle += 1
        continue
    bi, b = hufs[0]
    if b['ds'] != len(data):
        nbsmiss += 1
        continue
    t = huf_table(ob, b)
    mf = mfreq_of(t['symlens'])
    ml = {q: PM(mf, 11).solve(q, new_cmp) for q in (4, 5)}
    tot = {}
    for q in (4, 5):
        tot[q], _, _ = frame_model(t['vals'], ml[q], t['symlens'], data)
    b4 = run(W + 'port_force4', data)
    b5 = run(W + 'port_force5', data)
    rows.append({'oqm': r['oqm'], 'gap45': r['gap45'], 'm4': tot[4],
                 'm5': tot[5], 'f4': len(b4), 'f5': len(b5),
                 'seed': r['seed'], 'size': r['size'], 'k': r['k']})
print(f'scoped={len(rows)}/{len(g3)} nonsingle={nonsingle} bs-miss={nbsmiss}')
arg_ok = sum(1 for r in rows
             if (4 if r['m4'] < r['m5'] else (5 if r['m5'] < r['m4'] else 0))
             == r['oqm'])
ties = sum(1 for r in rows if r['m4'] == r['m5'])
print(f'OCC-model-argmin correct: {arg_ok}/{len(rows)} (ties={ties})')
for q in (4, 5):
    sub = [r for r in rows if r['oqm'] == q]
    ok = sum(1 for r in sub
             if (4 if r['m4'] < r['m5'] else (5 if r['m5'] < r['m4'] else 0))
             == q)
    t = sum(1 for r in sub if r['m4'] == r['m5'])
    d = Counter(r['m4'] - r['m5'] for r in sub)
    print(f'  oqm={q}: n={len(sub)} ok={ok} ties={t} dist={dict(sorted(d.items()))}')
# replica-with-data validation vs TRUE totals
e4 = [abs(r['m4'] - r['f4']) for r in rows]
e5 = [abs(r['m5'] - r['f5']) for r in rows]
print(f'|model4-TRUE4|: mean={sum(e4)/len(e4):.2f} max={max(e4)} exact={sum(1 for e in e4 if e==0)}')
print(f'|model5-TRUE5|: mean={sum(e5)/len(e5):.2f} max={max(e5)} exact={sum(1 for e in e5 if e==0)}')
# sign agreement model-vs-TRUE on (f4-f5)
agree = sum(1 for r in rows
            if ((r['m4'] - r['m5'] > 0) == (r['f4'] - r['f5'] > 0))
            and ((r['m4'] - r['m5'] < 0) == (r['f4'] - r['f5'] < 0)))
print(f'model-vs-TRUE argmin-sign agreement: {agree}/{len(rows)}')
miss = [r for r in rows if (4 if r['m4'] < r['m5'] else (5 if r['m5'] < r['m4'] else 0)) != r['oqm'] and r['m4'] != r['m5']]
print(f'hard-misses: {len(miss)}')
for r in miss[:10]:
    print(f"  MISS seed={r['seed']} n={r['size']} k={r['k']} oracle={r['oqm']} m4={r['m4']} m5={r['m5']} TRUE f4={r['f4']} f5={r['f5']}")
pickle.dump(rows, open(W + 'occ.pkl', 'wb'))
