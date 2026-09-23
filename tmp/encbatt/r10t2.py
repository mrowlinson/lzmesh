#!/usr/bin/env python3
"""R10 T2: s-aware total-cost test. Force-rung lens vs oracle rung labels."""
import json, subprocess, sys, pickle
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/tests/battery')
from r9pm import PM, mk_cmp, w23
import battery as B
from collections import Counter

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

# classify single-block HUF cells with nonconv rungs
cells = []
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
    cells.append((r['tag'], L, oq, pq, r['fail']))
c = Counter((oq, pq) for _, _, oq, pq, _ in cells)
print(f'single-blk nonconv: n={len(cells)} (oracle,port): {dict(c)}')
pickle.dump(cells, open(W + 't2cells.pkl', 'wb'))
# run force binaries on splits + random agree samples
want = [t for t, L, oq, pq, f in cells if oq != pq or pq == 'D'][:60]
want += [t for t, L, oq, pq, f in cells if oq == pq == 'U'][:20]
want = list(dict.fromkeys(want))
inp = {}
wset = set(want)
for seed in range(77):
    for iid, data in B.corpus_for_seed(seed, 'full'):
        if iid in wset:
            inp[iid] = data
print(f'inputs={len(inp)}/{len(want)}')

def run(prog, data):
    p = subprocess.run([prog, 'enc', 'e00'], input=data, capture_output=True)
    return p.stdout

info = {t: (L, oq, pq, f) for t, L, oq, pq, f in cells}
for tag in want:
    data = inp[tag]
    L, oq, pq, f = info[tag]
    n = run(PR + 'port_cli', data)
    u = run(W + 'port_forceUP', data)
    d = run(W + 'port_forceDOWN', data)
    o = run(PR + 'oracle_probe', data)
    print(f'o{oq}p{pq} {tag} L={L} oracle={len(o)} normal={len(n)} UP={len(u)} DN={len(d)} argmin={"U" if len(u)<len(d) else ("D" if len(d)<len(u) else "T")} o==UPbytes={o==u} o==DNbytes={o==d}')
