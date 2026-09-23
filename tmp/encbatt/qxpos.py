import json, glob, os
C = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache'
for f in sorted(glob.glob(C + '/*.json')):
    tag = os.path.basename(f)[:-5]
    info = json.load(open(f))
    ol = {int(k): v for k, v in info['olens'].items()}
    Q, S = {}, {}
    for line in open('%s/%s.qx' % (C, tag)):
        p = line.split()
        if line.startswith('Q q=') and p[2].startswith('qm='):
            q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
            if 'tot=' in line:
                kv = dict(x.split('=') for x in p[3:] if '=' in x)
                Q[(q, qm)] = (int(kv['tot']), int(kv['ctot']), int(kv['data']), int(kv['meta']))
        elif line.startswith('L q='):
            q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
            si = p.index('S:'); mi = p.index('M:')
            S[q] = dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[si + 1:mi])
    if not Q:
        continue
    qs = sorted(set(q for q, qm in Q))
    # per-q best tot/ctot over qm
    tq = {q: min(Q[(q, qm)][0] for (qq, qm) in Q if qq == q) for q in qs}
    cq = {q: min(Q[(q, qm)][1] for (qq, qm) in Q if qq == q) for q in qs}
    oset = sorted(q for q in S if S[q] == ol)
    bt = min(tq, key=lambda q: (tq[q], q))
    bc = min(cq, key=lambda q: (cq[q], q))
    mark = '' if not oset or bt in oset else '  <-- TOTOPT %d not in %s' % (bt, oset)
    markc = '' if not oset or bc in oset else '  <-- CTOTOPT %d not in %s' % (bc, oset)
    print('%s ob=%d oset=%s tq=%s bt=%d%s | cqbt=%d%s' % (
        tag, info['oblen'], oset,
        ','.join('%d:%d' % (q, tq[q]) for q in qs), bt, mark, bc, markc))
