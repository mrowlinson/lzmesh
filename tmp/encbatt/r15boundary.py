#!/usr/bin/env python3
"""R15 BOUNDARY: local-sensitivity hunt around gap>=3-DN cells.
Regen 3 DN cells (alpha gap9, alpha gap3, zipf gap41); variants = size
sweep +-20 + 1500 random single-byte subs each. Per variant: oracle
nonconv 4v5 blocks with gap>=3 -> DN or UP? Flip census + feature
deltas (flipped vs stayed). NEW angle: maps the DN/UP boundary.
Output: stdout + r15work/boundary.pkl"""
import subprocess, sys, os, random, pickle
from collections import Counter
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r8walk import split_blocks, huf_table
from r9pm import PM, mk_cmp
from r8fit import mfreq_of

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/'
PR = ROOT + 'tmp/portrepo/'
W = ROOT + 'tmp/encbatt/r15work/'
os.makedirs(W, exist_ok=True)
new_cmp = mk_cmp(None, 'insert')

def run_cli(prog, data):
    p = subprocess.run([PR + prog, 'enc', 'e00'], input=data,
                       capture_output=True)
    return p.stdout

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

# regen bases: (tag, data, base_gap)
# alpha gap9: r13big seed137 n1000 k256
rng = random.Random(1000000 + 137)
SIZES13 = [1000, 1024, 1025, 2048, 4095, 4096, 4097, 9999, 20000]
data137 = None
for size in SIZES13:
    for k in (4, 16, 256):
        d = gen_alpha(rng, size, k)
        if size == 1000 and k == 256:
            data137 = d
# alpha gap3: r12 seed130 n2048 k256
rng = random.Random(1000000 + 130)
SIZES12 = [64, 100, 127, 128, 129, 255, 256, 257, 511, 512, 513,
           1000, 1024, 1025, 2048, 4095, 4096, 4097, 9999]
data130 = None
for size in SIZES12:
    for k in (2, 4, 16, 256):
        d = gen_alpha(rng, size, k)
        if size == 2048 and k == 256:
            data130 = d
# zipf gap41: xfam seed330 n1000 (rng order zipf,mix90,runs per size)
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

_m, _r = gen_mix90, gen_runs
rng = random.Random(2000000 + 330)
data330 = None
for size in (1000, 4097, 9999):
    dz = gen_zipf(rng, size)
    dm = _m(rng, size)
    dr = _r(rng, size)
    if size == 1000:
        data330 = dz

BASES = [('a137-gap9', data137), ('a130-gap3', data130),
         ('z330-gap41', data330)]

def blocks_of(data):
    out = []
    try:
        ob = run_cli('oracle_probe', data)
        oblks, _ = split_blocks(ob)
    except Exception:
        return out
    for bi, b in enumerate(oblks):
        if b['tag'] != 'COMP' or b.get('kind') != 'HUF':
            continue
        try:
            t = huf_table(ob, b)
        except Exception:
            continue
        mf = mfreq_of(t['symlens'])
        ml4 = PM(mf, 11).solve(4, new_cmp)
        ml5 = PM(mf, 11).solve(5, new_cmp)
        if ml4 is None or ml5 is None or ml4 == ml5:
            continue
        m4 = sum(mf[v] * ml4[v] for v in range(11))
        m5 = sum(mf[v] * ml5[v] for v in range(11))
        oq = [q for q, ml in ((4, ml4), (5, ml5)) if ml == t['mlens']]
        if not oq:
            continue
        out.append({'gap': m4 - m5, 'oqm': max(oq), 'mf': mf,
                    'nz': sum(1 for x in mf if x)})
    return out

allrows = []
for bi, (tag, base) in enumerate(BASES):
    bb = blocks_of(base)
    print(f'{tag}: base blocks(4v5)={[(b["gap"], b["oqm"]) for b in bb]}',
          flush=True)
    variants = []
    n = len(base)
    # size sweep +-20 (slice/extend with fixed pad)
    pad = bytes(random.Random(99).randrange(256) for _ in range(24))
    for L in range(n - 20, n + 21):
        if L <= 0:
            continue
        variants.append(('size', L,
                         base[:L] if L <= n else base + pad[:L - n]))
    # single-byte subs
    vrng = random.Random(5000 + bi)
    for _ in range(1500):
        pos = vrng.randrange(n)
        val = vrng.randrange(256)
        if val == base[pos]:
            val = (val + 1) & 0xff
        variants.append(('sub', pos, base[:pos] + bytes([val])
                         + base[pos + 1:]))
    rows = []
    for kind, key, data in variants:
        for b in blocks_of(data):
            if b['gap'] >= 3:
                rows.append({'kind': kind, 'gap': b['gap'],
                             'oqm': b['oqm'], 'mf': b['mf'],
                             'nz': b['nz']})
    allrows.append((tag, rows))
    c = Counter((r['kind'], r['oqm']) for r in rows)
    print(f'{tag}: variants={len(variants)} gap>=3 blocks={len(rows)} '
          f'{dict(sorted(c.items()))}', flush=True)
    for kind in ('size', 'sub'):
        sub = [r for r in rows if r['kind'] == kind]
        if sub:
            dn = [r for r in sub if r['oqm'] == 4]
            up = [r for r in sub if r['oqm'] == 5]
            import statistics as st
            dg = st.mean(r['gap'] for r in dn) if dn else float('nan')
            ug = st.mean(r['gap'] for r in up) if up else float('nan')
            print(f'  {kind}: n={len(sub)} DN={len(dn)} UP={len(up)} '
                  f'mean-gap DN={dg:.1f} UP={ug:.1f}', flush=True)
pickle.dump(allrows, open(W + 'boundary.pkl', 'wb'))
