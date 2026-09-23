#!/usr/bin/env python3
"""R10 T2c: (data+meta) bit totals per rung vs oracle choice."""
import json, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from r9pm import PM, mk_cmp, w23
from r8fit import mfreq_of

new_cmp = mk_cmp(None, 'insert')
W = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/r10work/'
rows = [json.loads(l) for l in open(W + 'e00census.jsonl')]

def w23m(nsym, maxlen):
    v = nsym & 0xFFFFFFFF; n = 0; M = 0xFFFFFFFF
    if (v & 0xFFFF0000) == 0: n += 16; v = (v << 16) & M
    if (v & 0xFF000000) == 0: n += 8; v = (v << 8) & M
    if (v & 0xF0000000) == 0: n += 4; v = (v << 4) & M
    if (v & 0xC0000000) == 0: n += 2; v = (v << 2) & M
    if (v & 0x80000000) == 0: n += 1
    w = 34 - n
    return w if w < maxlen else maxlen

def port_qm(mf, u):
    nz = sum(1 for x in mf if x)
    if nz <= 5:
        ml = {q: PM(mf, 11).solve(q, new_cmp) for q in (3, 4, 5)}
        if any(v is None for v in ml.values()):
            return None
        m = {q: sum(mf[v] * ml[q][v] for v in range(11)) for q in (3, 4, 5)}
        M = min(w23m(nz, 5), max(ml[5]))
        if M >= 5:
            return (5 if m[4] >= m[5] + 3 else 4, ml)
        if M == 4:
            gap = m[3] - m[4]
            maxmf = max(mf)
            up = (gap >= 3 and maxmf * 1000 < u * 843) or \
                 (gap == 2 and maxmf * 1000 < u * 730)
            return (4 if up else 3, ml)
        return (3, ml)
    ml = {q: PM(mf, 11).solve(q, new_cmp) for q in (4, 5)}
    if any(v is None for v in ml.values()):
        return None
    m = {q: sum(mf[v] * ml[q][v] for v in range(11)) for q in (4, 5)}
    return (5 if m[4] >= m[5] + 3 else 4, ml)

out = []
for r in rows:
    if len(r['oB']) != 1 or len(r['pB']) != 1:
        continue
    o, p = r['oB'][0], r['pB'][0]
    if not o.get('sl') or not p.get('sl') or o['tag'] != 'COMP':
        continue
    f = o['freq']
    pm = PM(f, 256)
    l10 = pm.solve(10, new_cmp)
    if l10 is None:
        continue
    u10 = sum(1 for x in f if x)
    umax = max(l10)
    L = max(2, min(10, min(w23(u10, 10), umax)))
    q0 = PM(f, 256).solve(L - 1, new_cmp)
    q1 = PM(f, 256).solve(L, new_cmp)
    if q0 is None or q1 is None or q0 == q1:
        continue
    oq = q1 == o['sl'] and 'U' or (q0 == o['sl'] and 'D' or '?')
    pq = q1 == p['sl'] and 'U' or (q0 == p['sl'] and 'D' or '?')
    if oq == '?' or pq == '?':
        continue
    d = {}
    for nm, qq in (('D', q0), ('U', q1)):
        data = sum(f[s] * qq[s] for s in range(256))
        mf = mfreq_of(qq)
        qm = port_qm(mf, sum(mf))
        if qm is None:
            break
        qv, ml = qm
        meta = sum(mf[v] * ml[qv][v] for v in range(11))
        d[nm] = (data, meta, qv, mf)
    else:
        gap_data = d['D'][0] - d['U'][0]
        gap_meta = d['D'][1] - d['U'][1]
        out.append((r['tag'], oq, pq, gap_data, gap_meta,
                    gap_data + gap_meta, d['D'][2], d['U'][2]))
print(f'n={len(out)}')
print('--- splits (o!=p) ---')
for x in sorted(out):
    if x[1] != x[2]:
        print('o%sp%s %s dData=%d dMeta=%d dTot=%d qmD=%d qmU=%d' % (x[1], x[2], x[0], x[3], x[4], x[5], x[6], x[7]))
print('--- agree-DN sample (o==p==D) ---')
for x in sorted(out):
    if x[1] == x[2] == 'D':
        print('oDpD %s dData=%d dMeta=%d dTot=%d qmD=%d qmU=%d' % (x[0], x[3], x[4], x[5], x[6], x[7]))
