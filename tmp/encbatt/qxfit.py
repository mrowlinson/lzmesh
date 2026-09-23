import subprocess, random, collections, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
from hufx import extract
P = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'
PX = P + '/probe-r4/probe_qx'
FN = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt/qxfit.bin'

def oracle(data):
    r = subprocess.run([P + '/oracle_probe', 'enc', 'e00'], input=data,
                       capture_output=True, timeout=120)
    b = r.stdout
    if not b or b[0] != 0x01:
        return None
    e = extract(b)
    if 'err' in e:
        return None
    return ({s: l for s, l in enumerate(e['lens']) if l},
            {s: l for s, l in enumerate(e['mlens']) if l}, len(b))

def portqx(data):
    open(FN, 'wb').write(data)
    r = subprocess.run([PX, FN], capture_output=True, text=True, timeout=120)
    Q, L = {}, {}
    for line in r.stdout.splitlines():
        p = line.split()
        if line.startswith('Q q='):
            q = int(p[1].split('=')[1]); qm = None
            if p[2].startswith('qm='):
                qm = int(p[2].split('=')[1])
            if 'FAIL' in line or 'DEGEN' in line or 'DECLINE' in line:
                if qm is not None:
                    Q[(q, qm)] = None
                continue
            if qm is None:
                continue
            kv = dict(x.split('=') for x in p[3:] if '=' in x)
            Q[(q, qm)] = (int(kv['tot']), int(kv['data']), int(kv['meta']),
                          int(kv['ctot']))
        elif line.startswith('L q='):
            q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
            si = p.index('S:'); mi = p.index('M:')
            S = dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[si + 1:mi])
            M = dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[mi + 1:])
            L[(q, qm)] = (S, M)
    return Q, L

def run_cell(tag, data):
    o = oracle(data)
    if o is None:
        return ('oracle-none',)
    ol, oml, oblen = o
    Q, L = portqx(data)
    feas = {k: v for k, v in Q.items() if v is not None}
    if not feas:
        return ('port-nofeas',)
    match = [k for k in feas if k in L and L[k][0] == ol and L[k][1] == oml]
    match_any = [k for k in L if L[k][0] == ol and L[k][1] == oml]
    symmatch = sorted(set(k[0] for k in L if L[k][0] == ol))
    best = min(feas, key=lambda k: (feas[k][0], k[0], k[1]))
    bestmax = min(feas, key=lambda k: (feas[k][0], -k[0], -k[1]))
    return {'tag': tag, 'oblen': oblen, 'match': match, 'match_any': match_any,
            'symmatch': symmatch, 'best': best, 'bestmax': bestmax,
            'besttot': feas[best][0],
            'mintot_match': min((feas[k][0] for k in match), default=None)}

random.seed(99)
cfgs = []
for t in range(60):
    n = random.choice([60, 100, 150, 250, 400, 700, 1200])
    k = random.choice([3, 4, 5, 6, 8, 10, 14, 20])
    alpha = random.sample(range(256), k)
    cfgs.append((n, k, alpha))

cells = []
# m30-E
cells.append(('m30-E', b'A' * 300 + b'B' * 12 + b'XYZ'))
for t in range(60):
    n, k, alpha = cfgs[t]
    r = random.Random(5000 + t)
    w = [r.random() ** 2 for _ in range(k)]
    tot = sum(w); w = [x / tot for x in w]
    cells.append(('t%d' % t, bytes(r.choices(alpha, weights=w, k=n))))
# textlike battery-analog
for seed, n in [(1, 300), (2, 700), (3, 1500)]:
    r = random.Random(seed)
    words = ["the", "mesh", "block", "token", "stream", "Apple", "codec",
             "battery", "seed", "diverge", "bytes", "encode", "decode"]
    out = bytearray()
    while len(out) < n:
        out += r.choice(words).encode() + b' '
    cells.append(('txt%d' % seed, bytes(out[:n])))
# sparse battery-analog
for seed, n in [(1, 700), (2, 1500)]:
    r = random.Random(100 + seed)
    b = bytearray(n)
    for _ in range(max(1, n // 64)):
        b[r.randrange(n)] = r.randrange(1, 256)
    cells.append(('sp%d' % seed, bytes(b)))

nhit = ntot = nnm = 0
nomatch = []
for tag, data in cells:
    r = run_cell(tag, data)
    if isinstance(r, tuple):
        print(tag, r[0]); continue
    ntot += 1
    hit = r['best'] in r['match']
    hitmax = r['bestmax'] in r['match']
    nhit += hit
    if not r['match']:
        nnm += 1
        nomatch.append(tag)
    flag = 'HIT' if hit else ('HITmax' if hitmax else 'MISS')
    print('%s oblen=%d sym=%s match=%s best=%s(%d)%s%s' % (
        tag, r['oblen'], r['symmatch'], r['match'], r['best'],
        r['besttot'], ' ' + flag if flag != 'HIT' else '',
        '' if r['match'] == r['match_any'] else ' ANY=' + str(r['match_any'])))
print('cells=%d argmin-tot-hit=%d nomatch=%d %s' % (ntot, nhit, nnm, nomatch))
