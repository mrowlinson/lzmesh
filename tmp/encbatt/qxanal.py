import json, glob, os
from collections import Counter
C = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxcache'

def load(tag):
    info = json.load(open('%s/%s.json' % (C, tag)))
    data = open('%s/%s.bin' % (C, tag), 'rb').read()
    Q, L = {}, {}
    for line in open('%s/%s.qx' % (C, tag)):
        p = line.split()
        if line.startswith('Q q='):
            q = int(p[1].split('=')[1])
            qm = int(p[2].split('=')[1]) if p[2].startswith('qm=') else None
            if qm is None:
                continue
            if 'FAIL' in line or 'DEGEN' in line or 'DECLINE' in line:
                Q[(q, qm)] = None
                continue
            kv = dict(x.split('=') for x in p[3:] if '=' in x)
            Q[(q, qm)] = {k: int(v) for k, v in kv.items()
                          if k in ('tot', 'data', 'meta', 'ctot', 'maxlen', 'nd', 'nz')}
        elif line.startswith('L q='):
            q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
            si = p.index('S:'); mi = p.index('M:')
            S = dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[si + 1:mi])
            M = dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[mi + 1:])
            L[(q, qm)] = (S, M)
    ol = {int(k): v for k, v in info['olens'].items()}
    oml = {int(k): v for k, v in info['omlens'].items()}
    fq = Counter(data)
    return {'tag': tag, 'info': info, 'fq': fq, 'Q': Q, 'L': L,
            'ol': ol, 'oml': oml}

tags = sorted(os.path.basename(f)[:-5] for f in glob.glob(C + '/*.json'))
cells = [load(t) for t in tags]
print('cells:', len(cells))

def data_of(fq, lens):
    return sum(fq[s] * l for s, l in lens.items())

# per-cell: match sets + oracle data optimality
n_nomatch = 0
for c in cells:
    feas = {k: v for k, v in c['Q'].items() if v is not None}
    c['feas'] = feas
    c['match'] = [k for k in feas if k in c['L'] and c['L'][k][0] == c['ol']
                  and c['L'][k][1] == c['oml']]
    c['symmatch'] = sorted(set(k[0] for k in c['L'] if c['L'][k][0] == c['ol']))
    c['do'] = data_of(c['fq'], c['ol'])
    # min data over port q at oracle maxlen
    omax = max(c['ol'].values())
    c['omax'] = omax
    c['dmin'] = min((c['Q'][(q, qm)]['data'] for (q, qm) in feas
                     if c['Q'][(q, qm)]['maxlen'] <= omax), default=None)
    if not c['match']:
        n_nomatch += 1
print('nomatch:', n_nomatch, [c['tag'] for c in cells if not c['match']])
print('--- oracle data vs port-min-data at oracle maxlen (nomatch/sym-only) ---')
for c in cells:
    if not c['match']:
        print('%s do=%d dmin=%s omax=%d sym=%s' % (
            c['tag'], c['do'], c['dmin'], c['omax'], c['symmatch']))

def score(name, key):
    hit = tot = 0
    miss = []
    for c in cells:
        if not c['feas'] or not c['match']:
            continue
        tot += 1
        b = min(c['feas'], key=lambda k: key(c, k))
        if b in c['match']:
            hit += 1
        else:
            miss.append(c['tag'])
    print('%-28s %3d/%3d %s' % (name, hit, tot,
          '' if hit == tot else str(miss[:12])))

print('--- scoreboard (argmin over feasible (q,qm)) ---')
score('tot,q,qm', lambda c, k: (c['feas'][k]['tot'], k[0], k[1]))
score('tot,-q,-qm', lambda c, k: (c['feas'][k]['tot'], -k[0], -k[1]))
score('ctot,q,qm', lambda c, k: (c['feas'][k]['ctot'], k[0], k[1]))
score('ctot,-q,-qm', lambda c, k: (c['feas'][k]['ctot'], -k[0], -k[1]))
score('data+meta,q,qm', lambda c, k: (c['feas'][k]['data'] + c['feas'][k]['meta'], k[0], k[1]))
score('data+meta,-q,-qm', lambda c, k: (c['feas'][k]['data'] + c['feas'][k]['meta'], -k[0], -k[1]))
for K in (4, 8, 12, 16, 24, 32):
    score('data+%dnd,-q' % K, lambda c, k, K=K: (c['feas'][k]['data'] + K * c['feas'][k]['nd'], -k[0], -k[1]))
for K in (8, 16, 24, 32):
    score('data+%dnd+q' % K, lambda c, k, K=K: (c['feas'][k]['data'] + K * c['feas'][k]['nd'], k[0], k[1]))
for K in (4, 8, 12):
    score('data+%dnz,-q' % K, lambda c, k, K=K: (c['feas'][k]['data'] + K * c['feas'][k]['nz'], -k[0], -k[1]))
# two-stage: q by sym objective, qm by meta objective
def score2(name, qkey, mkey):
    hit = tot = 0
    miss = []
    for c in cells:
        if not c['feas'] or not c['match']:
            continue
        tot += 1
        qs = sorted(set(k[0] for k in c['feas']))
        # sym cost per q: min over qm of nothing? use q-only features from any feas entry
        def qcost(q):
            v = c['feas'][(q, sorted(qm for (qq, qm) in c['feas'] if qq == q)[0])]
            return qkey(v, q)
        bq = min(qs, key=qcost)
        qms = sorted(qm for (qq, qm) in c['feas'] if qq == bq)
        bqm = min(qms, key=lambda qm: mkey(c['feas'][(bq, qm)], qm))
        if (bq, bqm) in c['match']:
            hit += 1
        else:
            miss.append(c['tag'])
    print('%-28s %3d/%3d %s' % (name, hit, tot,
          '' if hit == tot else str(miss[:12])))

print('--- two-stage ---')
score2('q:data+8nd/max qm:meta/max', lambda v, q: (v['data'] + 8 * v['nd'], -q), lambda v, qm: (v['meta'], -qm))
score2('q:data+8nd/min qm:meta/min', lambda v, q: (v['data'] + 8 * v['nd'], q), lambda v, qm: (v['meta'], qm))
score2('q:data+16nd/max qm:meta/max', lambda v, q: (v['data'] + 16 * v['nd'], -q), lambda v, qm: (v['meta'], -qm))
score2('q:ctot/max qm:meta/max', lambda v, q: (v['ctot'], -q), lambda v, qm: (v['meta'], -qm))
