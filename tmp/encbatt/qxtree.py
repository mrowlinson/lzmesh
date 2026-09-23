import json, glob, os, math, itertools
from collections import Counter
C = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache'
def w23(u, m=10):
    w = 34 - (32 - (u - 1).bit_length()) if u > 1 else 1
    return min(w, m)
rows = []
for f in sorted(glob.glob(C + '/*.json')):
    tag = os.path.basename(f)[:-5]
    info = json.load(open(f))
    data = open('%s/%s.bin' % (C, tag), 'rb').read()
    fq = Counter(data)
    n = len(data); used = len(fq)
    fs = sorted(fq.values(), reverse=True)
    H = -sum((x / n) * math.log2(x / n) for x in fs)
    ol = {int(k): v for k, v in info['olens'].items()}
    oml = {int(k): v for k, v in info['omlens'].items()}
    Q, S = {}, {}
    for line in open('%s/%s.qx' % (C, tag)):
        p = line.split()
        if line.startswith('Q q=') and p[2].startswith('qm=') and 'data=' in line:
            q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
            kv = dict(x.split('=') for x in p[3:] if '=' in x)
            Q[(q, qm)] = {k: int(kv[k]) for k in ('tot', 'data', 'meta', 'ctot', 'pads', 'idxsz', 'nd', 'nz')}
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
    eff = oset[0] if oset[0] <= L else L
    if eff == L - 1:
        taken = 1
    elif eff == L:
        taken = 0
    else:
        continue
    qms = sorted(set(qm for (q, qm), (s, m) in S.items() if q == eff and s == ol and m == oml))
    qm = qms[0] if qms else None
    def row(q):
        if qm is not None and (q, qm) in Q:
            return Q[(q, qm)]
        cands = [(qq, qmm) for (qq, qmm) in Q if qq == q]
        if not cands:
            return None
        return Q[min(cands, key=lambda k: Q[k]['tot'])]
    r0, r1 = row(L - 1), row(L)
    if r0 is None or r1 is None:
        continue
    feat = {'dD': r0['data'] - r1['data'], 'dM': r0['meta'] - r1['meta'],
            'dC': r0['ctot'] - r1['ctot'], 'dT': r0['tot'] - r1['tot'],
            'dP': r0['pads'] - r1['pads'], 'dI': r0['idxsz'] - r1['idxsz'],
            'n': n, 'used': used, 'L': L, 'w': w, 'umax': umax,
            'maxf': fs[0], 'f2': fs[1] if len(fs) > 1 else 0,
            'n1': sum(1 for x in fs if x == 1),
            'n2': sum(1 for x in fs if x <= 2),
            'nd': r1['nd'], 'nz': r1['nz'], 'H': H, 'maxfr': fs[0] / n}
    rows.append((tag, feat, taken))
print('fit rows:', len(rows), 'DOWN:', sum(t for _, _, t in rows))
FEATS = sorted(rows[0][1].keys())
# single stumps
best = []
for fn in FEATS:
    vals = sorted(set(r[1][fn] for r in rows))
    cands = [(vals[i] + vals[i + 1]) / 2 for i in range(len(vals) - 1)]
    for th in cands:
        for sense in (1, -1):  # 1: DOWN iff v<=th
            err = [r[0] for r in rows
                   if ((r[1][fn] <= th) == (sense == 1)) != bool(r[2])]
            best.append((len(err), 'DOWN iff %s %s %.4g' % (
                fn, '<=' if sense == 1 else '>', th), err))
best.sort()
print('--- top-5 single stumps ---')
for e, rule, err in best[:5]:
    print('err=%d %s %s' % (e, rule, err))
# depth-2: stump then stump on errors? do full pair search on top features
top = ['dD', 'dC', 'dT', 'maxfr', 'n', 'used', 'dM', 'dP', 'L', 'maxf', 'n1', 'n2', 'H']
b2 = []
for f1, f2 in itertools.combinations(top, 2):
    v1 = sorted(set(r[1][f1] for r in rows))
    v2 = sorted(set(r[1][f2] for r in rows))
    t1 = [(v1[i] + v1[i + 1]) / 2 for i in range(len(v1) - 1)]
    t2 = [(v2[i] + v2[i + 1]) / 2 for i in range(len(v2) - 1)]
    for a in t1:
        left = [r for r in rows if r[1][f1] <= a]
        right = [r for r in rows if r[1][f1] > a]
        if not left or not right:
            continue
        # majority on each side, then refine majority-impure side with f2
        for majL in (0, 1):
            for majR in (0, 1):
                e0 = [r[0] for r in left if r[2] != majL] + [r[0] for r in right if r[2] != majR]
                if len(e0) < 6:
                    b2.append((len(e0), '%s<=%.4g->%d else->%d' % (f1, a, majL, majR), e0))
print('--- depth-1 pairs err<6 ---')
b2.sort()
for e, rule, err in b2[:10]:
    print('err=%d %s %s' % (e, rule, err))
