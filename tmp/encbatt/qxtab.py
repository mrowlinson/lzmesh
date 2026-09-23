import json, glob, os
from collections import Counter
C = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache'

def load(tag):
    info = json.load(open('%s/%s.json' % (C, tag)))
    data = open('%s/%s.bin' % (C, tag), 'rb').read()
    Q = {}
    for line in open('%s/%s.qx' % (C, tag)):
        p = line.split()
        if line.startswith('L q='):
            q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
            si = p.index('S:'); mi = p.index('M:')
            S = dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[si + 1:mi])
            M = dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[mi + 1:])
            Q[(q, qm)] = (S, M)
    ol = {int(k): v for k, v in info['olens'].items()}
    oml = {int(k): v for k, v in info['omlens'].items()}
    return tag, Counter(data), Q, ol, oml, info

def w23(u, m=10):
    import math
    if u <= 1:
        return 1
    w = 34 - (32 - (u - 1).bit_length())
    return min(w, m)

print('tag n used umax omax qset qmset | maxf top2 | w23used')
tags = sorted(os.path.basename(f)[:-5] for f in glob.glob(C + '/*.json'))
for t in tags:
    tag, fq, Q, ol, oml, info = load(t)
    n = sum(fq.values())
    used = len(fq)
    # umax = maxlen of port q10
    l10 = [v for (q, qm), v in Q.items() if q == 10]
    umax = max(l10[0][0].values()) if l10 else -1
    omax = max(ol.values())
    qs = sorted(set(q for (q, qm), (S, M) in Q.items() if S == ol))
    qms = sorted(set(qm for (q, qm), (S, M) in Q.items() if S == ol and M == oml))
    fs = sorted(fq.values(), reverse=True)
    print('%s n=%d used=%d umax=%d omax=%d q=%s qm=%s | maxf=%d f2=%d | w=%d' % (
        tag, n, used, umax, omax, qs, qms,
        fs[0], fs[1] if len(fs) > 1 else -1, w23(used)))
