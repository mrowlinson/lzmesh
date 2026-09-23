import subprocess, json, glob, random, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encbatt')
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/tests/battery')
from hufx import extract
from collections import Counter
import battery as B
P = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo'
R = P + '/results'

r5 = set()
for f in sorted(glob.glob(R + '/encbatt-r5/shard*/findings.jsonl')):
    for line in open(f):
        d = json.loads(line)
        r5.add((d.get('selector'), d.get('input')))

def enc(exe, sel, data):
    r = subprocess.run([P + '/' + exe, 'enc', sel], input=data,
                       capture_output=True, timeout=120)
    return r.stdout

found = []
for seed in range(77):
    for iid, data in B.corpus_for_seed(seed, 'full'):
        if ('0xe00', iid) in r5:
            continue
        if len(data) > 16393 or len(data) < 4:
            continue
        ob = enc('oracle_probe', 'e00', data)
        if not ob or ob[0] != 0x01:
            continue
        try:
            e = extract(ob)
        except Exception:
            continue
        if 'err' in e:
            continue
        ol = {s: l for s, l in enumerate(e['lens']) if l}
        oml = {s: l for s, l in enumerate(e['mlens']) if l}
        bm = 0
        for s, l in ol.items():
            if l:
                bm |= (1 << (s // 8))
        vals = []
        for g in range(32):
            if bm >> g & 1:
                for j in range(8):
                    vals.append(ol.get(g * 8 + j, 0))
        mf = Counter(vals)
        if len(mf) != 5:
            continue
        # umaxm via probe: need port lens... use oracle lens->mfreq->solve? use qx probe
        open('/tmp/idv.bin', 'wb').write(data)
        r = subprocess.run([P + '/probe-r4/probe_qx', '/tmp/idv.bin'],
                           capture_output=True, text=True, timeout=120)
        # find oracle q (sym match) then meta gap34 + umaxm
        S = {}
        Q = {}
        for line in r.stdout.splitlines():
            p = line.split()
            if line.startswith('L q='):
                q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
                si = p.index('S:'); mi = p.index('M:')
                S[(q, qm)] = (dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[si + 1:mi]),
                              dict((int(t.split(':')[0]), int(t.split(':')[1])) for t in p[mi + 1:]))
            elif line.startswith('Q q=') and 'meta=' in line:
                q = int(p[1].split('=')[1]); qm = int(p[2].split('=')[1])
                kv = dict(x.split('=') for x in p[3:] if '=' in x)
                Q[(q, qm)] = int(kv['meta'])
        oset = sorted(set(q for (q, qm), (s, m) in S.items() if s == ol))
        if not oset:
            continue
        oq = oset[0]
        qms = sorted(set(qm for (q, qm), (s, m) in S.items() if q == oq and s == ol and m == oml))
        if not qms:
            continue
        m5l = next((S[(q, qm)][1] for (q, qm) in S if q == oq and qm == 5), {})
        umaxm = max(m5l.values()) if m5l else 0
        if umaxm != 4:
            continue
        m3 = Q.get((oq, 3)); m4 = Q.get((oq, 4))
        if m3 is None or m4 is None:
            continue
        gap = m3 - m4
        ratio = max(mf.values()) / len(vals)
        rule4 = (gap >= 3 and ratio < 0.843) or (gap == 2 and ratio < 0.73)
        ok = (4 in qms) == rule4 or (3 in qms and 4 in qms)
        print('%s oqm=%s gap=%d ratio=%.3f rule4=%s %s' % (
            iid, qms, gap, ratio, rule4, 'OK' if (4 in qms) == rule4 else 'MISS'))
        found.append(((4 in qms) == rule4))
        if len(found) >= 25:
            break
    if len(found) >= 25:
        break
print('IDENT-nz5-umaxm4: %d/%d rule-correct' % (sum(found), len(found)))
