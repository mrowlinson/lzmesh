#!/usr/bin/env python3
"""R10 qm4: preservation scan (port-side M==4 rule change impact, ALL blocks)
+ A4b oracle-side gap2 census incl diff-sym blocks."""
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

def port_qm_decide(mf, u):
    """Mirror C nz<=5 branch. Returns (qm, M, gap) or None."""
    nz = sum(1 for x in mf if x)
    if nz > 5:
        return None
    ml = {q: PM(mf, 11).solve(q, new_cmp) for q in (3, 4, 5)}
    if any(v is None for v in ml.values()):
        return None
    m = {q: sum(mf[v] * ml[q][v] for v in range(11)) for q in (3, 4, 5)}
    M = min(w23(nz, 5), max(ml[5]))
    if M >= 5:
        qm = 5 if m[4] >= m[5] + 3 else 4
        return (qm, M, m[4] - m[5], ml)
    if M == 4:
        gap = m[3] - m[4]
        maxmf = max(mf)
        up = (gap >= 3 and maxmf * 1000 < u * 843) or \
             (gap == 2 and maxmf * 1000 < u * 730)
        return (4 if up else 3, M, gap, ml)
    return (3, M, None, ml)

rows = [json.loads(l) for l in open(W)]
moved = []  # port-side M==4 gap<3 nonconv (would flip 3->4)
m4_all = Counter()
for r in rows:
    for o, p in zip(r['oB'], r['pB']):
        if not p.get('sl'):
            continue
        mf = mfreq_of(p['sl'])
        nz = sum(1 for x in mf if x)
        if nz > 5:
            continue
        u = p.get('used', sum(mf))
        d = port_qm_decide(mf, u)
        if d is None:
            continue
        qm, M, gap, ml = d
        if M == 4:
            conv = (ml[3] == ml[4])
            m4_all[(qm, conv)] += 1
            if qm == 3 and not conv:
                moved.append((r['tag'], o.get('blk'), mf, gap, u,
                              max(mf), o.get('sl') == p.get('sl'),
                              r['fail']))
print('port-side M==4 (qm,conv34):', dict(m4_all))
print(f'blocks flipped by always-4: {len(moved)}')
for x in moved:
    print('  FLIP tag=%s blk=%s mf=%s gap=%s u=%d maxmf=%d zf=%.3f samesym=%s fail=%s' %
          (x[0], x[1], x[2], x[3], x[4], x[5], x[5] / x[4], x[6], x[7]))
# A4b: oracle-side gap45==2 census, ALL blocks (incl diff-sym oracle side)
gap2up = []; gap2dn = []
for r in rows:
    for o, p in zip(r['oB'], r['pB']):
        if not o.get('sl'):
            continue
        mf = mfreq_of(o['sl'])
        ml = {q: PM(mf, 11).solve(q, new_cmp) for q in (3, 4, 5)}
        if any(v is None for v in ml.values()):
            continue
        if ml[4] == ml[5]:
            continue
        m = {q: sum(mf[v] * ml[q][v] for v in range(11)) for q in (4, 5)}
        if m[4] - m[5] != 2:
            continue
        oq5 = (o['ml'] == ml[5])
        oq4 = (o['ml'] == ml[4])
        if not (oq5 or oq4):
            print('  UNMATCHED-O', r['tag'], o.get('blk'), mf)
            continue
        rec = (r['tag'], o.get('blk'), mf, o.get('bs'), o.get('used'),
               o.get('sl') == (p.get('sl') if p.get('sl') else None))
        (gap2up if oq5 else gap2dn).append(rec)
print(f'oracle-side gap45==2: UP={len(gap2up)} DN={len(gap2dn)}')
cmf_dn = Counter(tuple(x[2]) for x in gap2dn)
print(f'DN distinct mfreq: {len(cmf_dn)}')
for k in sorted(cmf_dn):
    print('  DN mf=%s n=%d' % (list(k), cmf_dn[k]))
for x in gap2up:
    print('  UP tag=%s blk=%s mf=%s bs=%s u=%s samesym=%s' % x)
