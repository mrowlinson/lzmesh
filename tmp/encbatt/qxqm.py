import json, glob, os
C = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache'
def w23(u, m):
    w = 34 - (32 - (u - 1).bit_length()) if u > 1 else 1
    return min(w, m)
print('tag used nz@ oq qmset w23nz w23nz-1')
for f in sorted(glob.glob(C + '/*.json')):
    tag = os.path.basename(f)[:-5]
    info = json.load(open(f))
    ol = {int(k): v for k, v in info['olens'].items()}
    oml = {int(k): v for k, v in info['omlens'].items()}
    Q, S = {}, {}
    for line in open('%s/%s.qx' % (C, tag)):
        p = line.split()
        if line.startswith('Q q=') and p[2].startswith('qm=') and 'nz=' in line:
            q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
            kv = dict(x.split('=') for x in p[3:] if '=' in x)
            Q[(q, qm)] = (int(kv['tot']), int(kv['data']), int(kv['meta']), int(kv['nz']))
        elif line.startswith('L q='):
            q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
            si = p.index('S:'); mi = p.index('M:')
            S[(q, qm)] = (dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[si + 1:mi]),
                          dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[mi + 1:]))
    oset = sorted(set(q for (q, qm), (s, m) in S.items() if s == ol))
    if not oset:
        continue
    oq = oset[0]
    qms = sorted(set(qm for (q, qm), (s, m) in S.items() if q == oq and s == ol and m == oml))
    nz = Q.get((oq, qms[0] if qms else 3), (None, None, None, None))[3]
    if nz is None:
        nz = next((Q[(q, qm)][3] for (q, qm) in Q if q == oq), None)
    used = len(json.loads(open('%s/%s.json' % (C, tag)).read())['olens'])
    print('%s used=%d nz=%s oq=%d qm=%s w=%d w-1=%d' % (tag, used, nz, oq, qms, w23(nz, 5) if nz else -1, (w23(nz, 5) - 1) if nz else -1))
