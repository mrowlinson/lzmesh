#!/usr/bin/env python3
"""R10 T2b: ALL rung splits + data/tot gaps for 2D rule search."""
import json, subprocess, sys, pickle
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/tests/battery')
from r9pm import PM, mk_cmp, w23
import battery as B

new_cmp = mk_cmp(None, 'insert')
PR = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/'
W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r10work/'
rows = [json.loads(l) for l in open(W + 'e00census.jsonl')]

def rungs_of(freq):
    pm = PM(freq, 256)
    l10 = pm.solve(10, new_cmp)
    if l10 is None:
        return None
    u10 = sum(1 for x in freq if x)
    umax = max(l10)
    L = min(w23(u10, 10), umax)
    L = max(2, min(10, L))
    out = {}
    for q in (L - 1, L):
        out[q] = PM(freq, 256).solve(q, new_cmp)
    return L, out

def run(prog, data):
    p = subprocess.run([prog, 'enc', 'e00'], input=data, capture_output=True)
    return p.stdout

splits = []  # single-block
for r in rows:
    if len(r['oB']) != 1 or len(r['pB']) != 1:
        continue
    o, p = r['oB'][0], r['pB'][0]
    if not o.get('sl') or not p.get('sl') or o['tag'] != 'COMP':
        continue
    rr = rungs_of(o['freq'])
    if rr is None:
        continue
    L, rq = rr
    if rq[L - 1] is None or rq[L] is None or rq[L - 1] == rq[L]:
        continue
    oq = rq[L] == o['sl'] and 'U' or (rq[L - 1] == o['sl'] and 'D' or '?')
    pq = rq[L] == p['sl'] and 'U' or (rq[L - 1] == p['sl'] and 'D' or '?')
    if oq in ('U', 'D') and pq in ('U', 'D') and oq != pq:
        f = o['freq']
        dD = sum(f[s] * rq[L - 1][s] for s in range(256))
        dU = sum(f[s] * rq[L][s] for s in range(256))
        n2 = sum(1 for x in f if x in (1, 2))
        splits.append((r['tag'], L, oq, pq, dD - dU, n2, o.get('bs')))
print(f'splits={len(splits)}')
wset = set(t for t, *_ in splits)
inp = {}
for seed in range(77):
    for iid, data in B.corpus_for_seed(seed, 'full'):
        if iid in wset:
            inp[iid] = data
for tag, L, oq, pq, dgap, n2, bs in sorted(splits):
    data = inp[tag]
    u = run(W + 'port_forceUP', data)
    d = run(W + 'port_forceDOWN', data)
    print(f'o{oq}p{pq} {tag} L={L} bs={bs} dataGap(D-U)={dgap} n2={n2} totU={len(u)} totD={len(d)} totGap={len(d)-len(u)}')
# also: multi-block splits (R9 55-set analog): per-block rung labels
print('--- multi-block splits ---')
n = 0
for r in rows:
    if len(r['oB']) <= 1:
        continue
    for o, p in zip(r['oB'], r['pB']):
        if not o.get('sl') or not p.get('sl'):
            continue
        rr = rungs_of(o['freq'])
        if rr is None:
            continue
        L, rq = rr
        if rq[L - 1] is None or rq[L] is None or rq[L - 1] == rq[L]:
            continue
        oq = rq[L] == o['sl'] and 'U' or (rq[L - 1] == o['sl'] and 'D' or '?')
        pq = rq[L] == p['sl'] and 'U' or (rq[L - 1] == p['sl'] and 'D' or '?')
        if oq in ('U', 'D') and pq in ('U', 'D') and oq != pq:
            f = o['freq']
            dD = sum(f[s] * rq[L - 1][s] for s in range(256))
            dU = sum(f[s] * rq[L][s] for s in range(256))
            print(f'o{oq}p{pq} {r["tag"]} blk{o.get("blk")} L={L} bs={o.get("bs")} dataGap={dD-dU}')
            n += 1
print(f'multi splits={n}')
