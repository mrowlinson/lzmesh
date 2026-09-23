import json, glob, os
from collections import Counter
C = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache'
def w23(u, m=10):
    w = 34 - (32 - (u - 1).bit_length()) if u > 1 else 1
    return min(w, m)
print('tag taken dD SAV COST | maxfr nMarg')
for f in sorted(glob.glob(C + '/*.json')):
    tag = os.path.basename(f)[:-5]
    info = json.load(open(f))
    data = open('%s/%s.bin' % (C, tag), 'rb').read()
    fq = Counter(data)
    n = len(data); used = len(fq)
    maxfr = max(fq.values()) / n
    ol = {int(k): v for k, v in info['olens'].items()}
    S = {}
    for line in open('%s/%s.qx' % (C, tag)):
        p = line.split()
        if line.startswith('L q='):
            q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
            si = p.index('S:')
            mi = p.index('M:')
            S[q] = dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[si + 1:mi])
    if 10 not in S:
        continue
    umax = max(S[10].values()); w = w23(used); L = min(w, umax)
    oset = sorted(set(q for q in S if S[q] == ol))
    if not oset:
        continue
    eff = oset[0] if oset[0] <= L else L
    taken = 'D' if eff == L - 1 else ('U' if eff == L else '?')
    if (L - 1) not in S or L not in S:
        continue
    a, b = S[L - 1], S[L]
    SAV = sum(fq[s] * (b[s] - a[s]) for s in fq if a.get(s, 0) < b.get(s, 0))
    COST = sum(fq[s] * (a[s] - b[s]) for s in fq if a.get(s, 0) > b.get(s, 0))
    nM = sum(1 for s in fq if a.get(s, 0) != b.get(s, 0))
    print('%s %s dD=%d SAV=%d COST=%d nM=%d maxfr=%.3f' % (tag, taken, COST - SAV, SAV, COST, nM, maxfr))
