#!/usr/bin/env python3
"""R10 qm2: per-side mfreq, converged-rung-aware qm census."""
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

def rungs(mf):
    ml = {}
    for q in (3, 4, 5):
        ml[q] = PM(mf, 11).solve(q, new_cmp)
    return ml

rows = [json.loads(l) for l in open(W)]
same_sym = 0
qmdiff = []   # (tag,blk,mf,nz,M,gap34,gap45,u,maxmf,o_sets,p_sets)
bound34 = []  # same-sym M==4 blocks: (gap34, oracle_up4, port_up4, ...)
bound45 = []  # same-sym M==5|nz>5 blocks
unm_o = Counter(); unm_p = Counter()
n_huf = 0
for r in rows:
    for o, p in zip(r['oB'], r['pB']):
        if not o.get('sl') or not p.get('sl'):
            continue
        n_huf += 1
        if o['sl'] != p['sl']:
            continue
        same_sym += 1
        mf = mfreq_of(o['sl'])
        nz = sum(1 for x in mf if x)
        ml = rungs(mf)
        m = {q: (sum(mf[v] * ml[q][v] for v in range(11)) if ml[q] else None)
             for q in (3, 4, 5)}
        umaxm = max(ml[5]) if ml[5] else 0
        M = min(w23(nz, 5), umaxm)
        oq = tuple(q for q in (3, 4, 5) if ml[q] == o['ml'])
        pq = tuple(q for q in (3, 4, 5) if ml[q] == p['ml'])
        if not oq:
            unm_o[(r['tag'], o.get('blk'))] += 1
            continue
        if not pq:
            unm_p[(r['tag'], o.get('blk'))] += 1
            continue
        u = o.get('used', sum(mf)); maxmf = max(mf)
        gap34 = (m[3] - m[4]) if m[3] is not None and m[4] is not None else None
        gap45 = (m[4] - m[5]) if m[4] is not None and m[5] is not None else None
        o_up4 = 4 in oq or 5 in oq
        p_up4 = 4 in pq or 5 in pq
        o_up5 = (5 in oq) and (ml[4] != ml[5])
        p_up5 = (5 in pq) and (ml[4] != ml[5])
        conv45 = (ml[4] == ml[5])
        conv34 = (ml[3] == ml[4])
        if o['ml'] != p['ml']:
            qmdiff.append((r['tag'], o.get('blk'), mf, nz, M, gap34, gap45,
                           u, maxmf, oq, pq, r['fail']))
        if nz <= 5 and M == 4 and not conv34:
            bound34.append((gap34, o_up4, p_up4, r['tag'], o.get('blk'),
                            mf, u, maxmf, r['fail']))
        if (nz > 5 or M == 5) and not conv45:
            bound45.append((gap45, o_up5, p_up5, r['tag'], o.get('blk'),
                            mf, u, maxmf, r['fail']))
print(f'huf={n_huf} same_sym={same_sym} unm_o={len(unm_o)} unm_p={len(unm_p)}')
print(f'qmdiff same-sym blocks={len(qmdiff)}')
for x in qmdiff[:30]:
    print('  QD tag=%s blk=%s mf=%s nz=%d M=%d gap34=%s gap45=%s u=%d maxmf=%d zf=%.3f oq=%s pq=%s fail=%s' %
          (x[0], x[1], x[2], x[3], x[4], x[5], x[6], x[7], x[8], x[8]/x[7], x[9], x[10], x[11]))
print('--- unm_o examples ---')
for k in list(unm_o)[:6]: print('  ', k)
print('--- unm_p examples ---')
for k in list(unm_p)[:6]: print('  ', k)
# boundary 3v4
c34 = Counter((g, o, p) for g, o, p, *_ in bound34)
print(f'--- 3v4 boundary n={len(bound34)}: (gap34,oracle_up4,port_up4)={dict(c34)}')
for x in bound34:
    if x[1] != x[2]:
        print('  SPLIT34 gap=%s o=%s p=%s tag=%s blk=%s mf=%s u=%d maxmf=%d zf=%.3f fail=%s' %
              (x[0], x[1], x[2], x[3], x[4], x[5], x[6], x[7], x[7]/x[6], x[8]))
# boundary 4v5
c45 = Counter((g, o, p) for g, o, p, *_ in bound45)
print(f'--- 4v5 boundary n={len(bound45)}: (gap45,oracle_up5,port_up5)={dict(sorted(c45.items()))}')
for x in bound45:
    if x[1] != x[2]:
        print('  SPLIT45 gap=%s o=%s p=%s tag=%s blk=%s mf=%s u=%d maxmf=%d zf=%.3f fail=%s' %
              (x[0], x[1], x[2], x[3], x[4], x[5], x[6], x[7], x[7]/x[6], x[8]))
