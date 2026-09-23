import json, glob, os, math, itertools
from collections import Counter
C1 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache'
C2 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache2'
def w23(u, m=10):
    w = 34 - (32 - (u - 1).bit_length()) if u > 1 else 1
    return min(w, m)
rows = []
for C in (C1, C2):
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
        # skip non-binding (same lens both rungs)
        if eff == L and oset[0] > L:
            pass  # converged-above: UP label ok (bytes same)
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
FEATS = ['dD', 'dM', 'dC', 'dT', 'dP', 'dI', 'n', 'used', 'L', 'w', 'umax',
         'maxf', 'f2', 'n1', 'n2', 'nd', 'nz', 'H', 'maxfr']
best = []
for fn in FEATS:
    vals = sorted(set(r[1][fn] for r in rows))
    cands = [(vals[i] + vals[i + 1]) / 2 for i in range(len(vals) - 1)]
    for th in cands:
        for sense in (1, -1):
            err = [r[0] for r in rows
                   if ((r[1][fn] <= th) == (sense == 1)) != bool(r[2])]
            best.append((len(err), fn, th, sense, err))
best.sort()
print('--- top-6 single stumps ---')
for e, fn, th, s, err in best[:6]:
    print('err=%d DOWN iff %s %s %.4g' % (e, fn, '<=' if s == 1 else '>', th))
# current tree score
cur = [r[0] for r in rows if ((r[1]['dD'] <= 2 or r[1]['dT'] <= -2)) != bool(r[2])]
print('current-tree err=%d' % len(cur))
# depth-2
def best_stump(rs):
    out = (len(rs) + 1, None, None, None, None)
    labs = [r[2] for r in rs]
    if len(set(labs)) == 1:
        return (0, None, None, labs[0], [])
    for fn in FEATS:
        vals = sorted(set(r[1][fn] for r in rs))
        for i in range(len(vals) - 1):
            th = (vals[i] + vals[i + 1]) / 2
            for s in (0, 1):
                err = [r[0] for r in rs if ((r[1][fn] <= th) == bool(s)) != bool(r[2])]
                if len(err) < out[0]:
                    out = (len(err), fn, th, s, err)
    return out
results = []
for fn in FEATS:
    vals = sorted(set(r[1][fn] for r in rows))
    for i in range(len(vals) - 1):
        th = (vals[i] + vals[i + 1]) / 2
        L = [r for r in rows if r[1][fn] <= th]
        R = [r for r in rows if r[1][fn] > th]
        if not L or not R:
            continue
        eL, fnL, thL, sL, errL = best_stump(L)
        eR, fnR, thR, sR, errR = best_stump(R)
        results.append((eL + eR, fn, th, (fnL, thL, sL), (fnR, thR, sR), errL + errR))
results.sort()
print('--- top-6 depth-2 ---')
for e, fn, th, l, r, err in results[:6]:
    print('err=%d split %s<=%.4g L:%s R:%s' % (e, fn, th, l, r))
    print('   errcells:', err[:14])
