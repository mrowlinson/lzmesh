import json, glob, os
from collections import Counter
C = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache'
def w23(u, m=10):
    w = 34 - (32 - (u - 1).bit_length()) if u > 1 else 1
    return min(w, m)
print('tag L w umax used n taken | dD dM dC dT (L-1 minus L @qm-oracle-or-best)')
for f in sorted(glob.glob(C + '/*.json')):
    tag = os.path.basename(f)[:-5]
    info = json.load(open(f))
    data = open('%s/%s.bin' % (C, tag), 'rb').read()
    fq = Counter(data)
    used = len(fq)
    ol = {int(k): v for k, v in info['olens'].items()}
    oml = {int(k): v for k, v in info['omlens'].items()}
    Q, S = {}, {}
    for line in open('%s/%s.qx' % (C, tag)):
        p = line.split()
        if line.startswith('Q q=') and p[2].startswith('qm=') and 'data=' in line:
            q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
            kv = dict(x.split('=') for x in p[3:] if '=' in x)
            Q[(q, qm)] = {k: int(kv[k]) for k in ('tot', 'data', 'meta', 'ctot')}
        elif line.startswith('L q='):
            q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
            si = p.index('S:'); mi = p.index('M:')
            S[(q, qm)] = (dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[si + 1:mi]),
                          dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[mi + 1:]))
    if not Q:
        continue
    # umax = max sym maxlen over q (from solve convergence): use max data-q lens? approx via S at q=10
    s10 = next((S[(q, qm)][0] for (q, qm) in S if q == 10), None)
    if s10 is None:
        continue
    umax = max(s10.values())
    w = w23(used)
    L = min(w, umax)
    oset = sorted(set(q for (q, qm), (s, m) in S.items() if s == ol))
    if not oset:
        continue
    # binding? effective taken: smallest oset q if oset[0] <= L else L (converged above)
    eff = oset[0] if oset[0] <= L else L
    taken = 'DOWN' if eff == L - 1 else ('UP' if eff == L else 'OUT!')
    # oracle qm set at eff (for lens compare)
    qms = sorted(set(qm for (q, qm), (s, m) in S.items() if q == eff and s == ol and m == oml))
    qm = qms[0] if qms else None
    # deltas at oracle qm if available at both else min-tot qm per q
    def row(q):
        if qm is not None and (q, qm) in Q:
            return Q[(q, qm)]
        cands = [(qq, qmm) for (qq, qmm) in Q if qq == q]
        if not cands:
            return None
        return Q[min(cands, key=lambda k: Q[k]['tot'])]
    r0, r1 = row(L - 1), row(L)
    if r0 is None or r1 is None:
        print('%s L=%d w=%d umax=%d used=%d n=%d taken=%s INFEAS' % (tag, L, w, umax, used, len(data), taken))
        continue
    print('%s L=%d w=%d umax=%d used=%d n=%d taken=%s qm=%s | dD=%d dM=%d dC=%d dT=%d' % (
        tag, L, w, umax, used, len(data), taken, qm,
        r0['data'] - r1['data'], r0['meta'] - r1['meta'],
        r0['ctot'] - r1['ctot'], r0['tot'] - r1['tot']))
