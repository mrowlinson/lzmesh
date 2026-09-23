#!/usr/bin/env python3
"""R10 qm: decision census from e00census.jsonl. Match qm rungs, boundary fits."""
import json, sys
from collections import Counter
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r9pm import PM, port_cmp, mk_cmp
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
print(f'rows={len(rows)}')
dec = Counter()
qm_up_o = []   # oracle UP cases at boundary
m4_gap12 = []  # M==4 gap<=2 details
m5_gap23 = []  # M==5/nz>5 gap<=3 details
unmatched = Counter()
n_huf = 0
for r in rows:
    for o, p in zip(r['oB'], r['pB']):
        if not o.get('sl') or not p.get('sl'):
            continue
        n_huf += 1
        sl = o['sl']
        mf = mfreq_of(sl)
        nz = sum(1 for x in mf if x)
        ml = {}
        for q in (3, 4, 5):
            pm = PM(mf, 11)
            ml[q] = pm.solve(q, new_cmp)
        m = {q: (sum(mf[v] * ml[q][v] for v in range(11)) if ml[q] else None)
             for q in (3, 4, 5)}
        umaxm = max(ml[5]) if ml[5] else None
        M = min(w23(nz, 5), umaxm) if umaxm else None
        oq = [q for q in (3, 4, 5) if ml[q] == o['ml']]
        pq = [q for q in (3, 4, 5) if ml[q] == p['ml']]
        if not oq or not pq:
            unmatched[(tuple(oq), tuple(pq), r['tag'])] += 1
            continue
        oqm, pqm = max(oq), max(pq)  # highest matching rung
        u = o.get('used', sum(mf))
        maxmf = max(mf)
        gap34 = (m[3] - m[4]) if m[3] is not None and m[4] is not None else None
        gap45 = (m[4] - m[5]) if m[4] is not None and m[5] is not None else None
        key = (nz <= 5, M, oqm, pqm)
        dec[key] += 1
        if nz <= 5 and M == 4 and gap34 is not None and gap34 <= 2:
            m4_gap12.append((r['tag'], o.get('blk'), oqm, pqm, gap34,
                             mf, u, maxmf, r['fail']))
        if (nz > 5 or M == 5) and gap45 is not None and gap45 <= 3:
            m5_gap23.append((r['tag'], o.get('blk'), oqm, pqm, gap45,
                             mf, u, maxmf, r['fail']))
print(f'huf blocks={n_huf} unmatched={len(unmatched)}')
for k in sorted(dec):
    print('  dec nz<=5=%s M=%s oqm=%s pqm=%s: %d' % (k + (dec[k],)))
print('--- unmatched examples ---')
for k in list(unmatched)[:8]:
    print('  ', k)
# M==4 gap<=2: oracle UP(4) vs DOWN(3)?
up = [x for x in m4_gap12 if x[2] == 4]
dn = [x for x in m4_gap12 if x[2] == 3]
print(f'--- M==4 gap34<=2: n={len(m4_gap12)} oracleUP4={len(up)} oracleDN3={len(dn)}')
for x in up[:20]:
    tag, blk, oqm, pqm, gap, mf, u, maxmf, fail = x
    print(f'  UP tag={tag} blk={blk} gap={gap} mf={mf} u={u} maxmf={maxmf} zf={maxmf/u:.3f} port_qm={pqm} failcell={fail}')
c = Counter((x[4], x[2]) for x in m4_gap12)
print('  (gap,oqm) counts:', dict(c))
# M==5 gap<=3
up5 = [x for x in m5_gap23 if x[2] == 5]
dn5 = [x for x in m5_gap23 if x[2] == 4]
print(f'--- M==5|nz>5 gap45<=3: n={len(m5_gap23)} oracleUP5={len(up5)} oracleDN4={len(dn5)}')
c5 = Counter((x[4], x[2]) for x in m5_gap23)
print('  (gap,oqm) counts:', dict(c5))
for x in up5[:20]:
    tag, blk, oqm, pqm, gap, mf, u, maxmf, fail = x
    print(f'  UP tag={tag} blk={blk} gap={gap} mf={mf} u={u} maxmf={maxmf} zf={maxmf/u:.3f} port_qm={pqm} failcell={fail}')
