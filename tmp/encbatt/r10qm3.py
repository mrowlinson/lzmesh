#!/usr/bin/env python3
"""R10 qm3: oracle-never-3 check + A4b gap2 UP/DN sym-side features."""
import json, sys
from collections import Counter
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r9pm import PM, mk_cmp
from r8fit import mfreq_of

new_cmp = mk_cmp(None, 'insert')
W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r10work/e00census.jsonl'

def w23(nsym, maxlen):
    v = nsym & 0xFFFFFFFF; n = 0; M = 0xFFFFFFFF
    if (v & 0xFFFF0000) == 0: n += 16; v = (v << 16) & M
    if (v & 0xFF000000) == 0: n += 8; v = (v << 8) & M
    if (v & 0xF0000000) == 0: n += 4; v = (v << 4) & M
    if (v & 0xC0000000) == 0: n += 2; v = (v << 2) & M
    if (v & 0x80000000) == 0: n += 1
    w = 34 - n
    return w if w < maxlen else maxlen

rows = [json.loads(l) for l in open(W)]
o3 = Counter(); o3ex = []
gap2up = []; gap2dn = []
for r in rows:
    for o, p in zip(r['oB'], r['pB']):
        if not o.get('sl') or not p.get('sl') or o['sl'] != p['sl']:
            continue
        mf = mfreq_of(o['sl'])
        nz = sum(1 for x in mf if x)
        ml = {q: PM(mf, 11).solve(q, new_cmp) for q in (3, 4, 5)}
        if any(v is None for v in ml.values()):
            continue
        m = {q: sum(mf[v] * ml[q][v] for v in range(11)) for q in (3, 4, 5)}
        umaxm = max(ml[5]); M = min(w23(nz, 5), umaxm)
        oq = tuple(q for q in (3, 4, 5) if ml[q] == o['ml'])
        # oracle qm==3 cases
        if 3 in oq:
            conv = (ml[3] == ml[4])
            o3[(M, nz, conv)] += 1
            if not conv:
                o3ex.append((r['tag'], o.get('blk'), mf, M, nz, m[3]-m[4]))
        # gap2 4v5 population (non-conv)
        if ml[4] != ml[5] and m[4] - m[5] == 2:
            f = o['freq']
            u10 = sum(1 for x in f if x)
            n2 = sum(1 for x in f if x in (1, 2))
            umax = max(o['sl'])
            top = sorted(f, reverse=True)[:4]
            rec = (r['tag'], o.get('blk'), o.get('bs'), u10, n2, umax, top,
                   mf, 5 in oq, r['fail'])
            (gap2up if 5 in oq else gap2dn).append(rec)
print('oracle-qm3 census (M,nz,conv34):', dict(o3))
print('oracle-qm3 NONCONV examples:', o3ex[:10], 'n=', len(o3ex))
print(f'gap2: UP={len(gap2up)} DN={len(gap2dn)}')
print('--- UP sym-side ---')
for x in gap2up:
    print('  ', x)
c = Counter((x[3], x[4], x[5], tuple(x[6])) for x in gap2dn)
print(f'--- DN distinct (u10,n2,umax,top) profiles: {len(c)} / {len(gap2dn)}')
for k in sorted(c)[:12]:
    print('  ', k, c[k])
# UP profile in DN?
up_prof = set((x[3], x[4], x[5], tuple(x[6])) for x in gap2up)
print('UP profiles present in DN:', [k for k in up_prof if k in c])
# mfreq distribution in DN gap2
cmf = Counter(tuple(x[7]) for x in gap2dn)
print(f'DN distinct mfreq: {len(cmf)}; UP mfreq in DN: {tuple(gap2up[0][7]) in cmf}')
# sizes
print('UP bs:', sorted(set(x[2] for x in gap2up)))
print('DN bs range:', min(x[2] for x in gap2dn), max(x[2] for x in gap2dn))
