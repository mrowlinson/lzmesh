import json, glob, os
C = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache'
print('tag n used oq dloss_oq dloss_oqm1 | data ladder')
for f in sorted(glob.glob(C + '/*.json')):
    tag = os.path.basename(f)[:-5]
    info = json.load(open(f))
    ol = {int(k): v for k, v in info['olens'].items()}
    D, S = {}, {}
    for line in open('%s/%s.qx' % (C, tag)):
        p = line.split()
        if line.startswith('Q q=') and p[2].startswith('qm=') and 'data=' in line:
            q = int(p[1].split('=')[1])
            kv = dict(x.split('=') for x in p[3:] if '=' in x)
            D[q] = int(kv['data'])
        elif line.startswith('L q='):
            q = int(p[1].split('=')[1])
            si = p.index('S:')
            mi = p.index('M:')
            S[q] = dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[si + 1:mi])
    if not D:
        continue
    dinf = D[max(D)]
    oset = sorted(q for q in S if S[q] == ol)
    if not oset:
        continue
    oq = oset[0]
    lo = D[oq] - dinf
    lm1 = (D[oq - 1] - dinf) if (oq - 1) in D else None
    n = info['n']
    print('%s n=%d oq=%d lo=%d(%0.3f) lm1=%s | %s' % (
        tag, n, oq, lo, lo / n, lm1,
        ','.join('%d:%d' % (q, D[q] - dinf) for q in sorted(D))))
