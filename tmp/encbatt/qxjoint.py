import json, glob, os
from collections import Counter
C = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache'
def w23(u, m=10):
    w = 34 - (32 - (u - 1).bit_length()) if u > 1 else 1
    return min(w, m)
nq = nqm = ntot = 0
miss = []
for f in sorted(glob.glob(C + '/*.json')):
    tag = os.path.basename(f)[:-5]
    info = json.load(open(f))
    data = open('%s/%s.bin' % (C, tag), 'rb').read()
    used = len(Counter(data))
    ol = {int(k): v for k, v in info['olens'].items()}
    oml = {int(k): v for k, v in info['omlens'].items()}
    Q, S = {}, {}
    for line in open('%s/%s.qx' % (C, tag)):
        p = line.split()
        if line.startswith('Q q=') and p[2].startswith('qm=') and 'tot=' in line:
            q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
            kv = dict(x.split('=') for x in p[3:] if '=' in x)
            Q[(q, qm)] = {k: int(kv[k]) for k in ('tot', 'data', 'meta', 'ctot', 'nz')}
        elif line.startswith('L q='):
            q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
            si = p.index('S:'); mi = p.index('M:')
            S[(q, qm)] = (dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[si + 1:mi]),
                          dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[mi + 1:]))
    if not Q:
        continue
    s10 = next((S[(q, qm)][0] for (q, qm) in S if q == 10), None)
    if s10 is None:
        continue
    umax = max(s10.values()); w = w23(used); L = min(w, umax)
    oset = sorted(set(q for (q, qm), (s, m) in S.items() if s == ol))
    if not oset:
        continue
    ntot += 1
    # per-q meta ladder
    cands = []
    for q in (L - 1, L):
        qms = sorted(set(qm for (qq, qm) in S if qq == q))
        if not qms:
            continue
        # umaxm from qm=5 lens (unconstrained)
        m5 = next((S[(q, qm)][1] for qm in qms if (q, qm) in S and qm == 5), None)
        if m5 is None:
            m5 = S[(q, qms[-1])][1]
        umaxm = max(m5.values())
        nz = next((Q[(q, qm)]['nz'] for qm in qms if (q, qm) in Q), None)
        if nz is None:
            continue
        M = min(w23(nz, 5), umaxm)
        lad = [m for m in (M - 1, M) if m >= 1 and nz <= (1 << m)]
        if not lad:
            lad = [M]
        for qm in lad:
            if (q, qm) in Q:
                cands.append((Q[(q, qm)]['tot'], q, qm))
    if not cands:
        miss.append((tag, 'nocands')); continue
    bt = min(c[0] for c in cands)
    best = [(q, qm) for (t, q, qm) in cands if t == bt]
    # oracle match?
    om = [(q, qm) for (q, qm) in Q if (q, qm) in S and S[(q, qm)][0] == ol and S[(q, qm)][1] == oml]
    if not om:
        miss.append((tag, 'nomatch')); continue
    oq = set(q for q, qm in om)
    oqm_at = {}
    for q, qm in om:
        oqm_at.setdefault(q, set()).add(qm)
    bq = set(q for q, qm in best)
    qhit = bool(bq & oq)
    qmhit = any(qm in oqm_at.get(q, set()) for q, qm in best)
    nq += qhit
    nqm += (qhit and qmhit)
    if not (qhit and qmhit):
        miss.append((tag, 'best=%s oracle=%s bt=%d ob=%d' % (best, om, bt, info['oblen'])))
print('cells=%d q-hit=%d full-hit=%d' % (ntot, nq, nqm))
for m in miss:
    print(m)
