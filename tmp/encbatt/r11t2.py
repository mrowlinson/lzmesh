#!/usr/bin/env python3
"""R11 T2: bit-lane layout replica stats for all 355 t2tot singles.
Runs port_trystats (TRYSTATS per rung) + oracle/port lens. Labels: oracle oq
from t2tot, port pq recomputed from R6b rule via stats+r10 census freq.
Output: r11work/t2lane.pkl."""
import json, os, pickle, re, subprocess, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/tests/battery')
import battery as B

ROOT = '/Users/mrowlinson/Projects/LZMESH-cleanroom/'
W10 = ROOT + 'tmp/encbatt/r10work/'
W = ROOT + 'tmp/encbatt/r11work/'
PR = ROOT + 'tmp/portrepo/'

t2 = pickle.load(open(W10 + 't2tot.pkl', 'rb'))
print('t2tot:', len(t2))
wset = set(x['tag'] for x in t2)
inp = {}
for seed in range(77):
    for iid, data in B.corpus_for_seed(seed, 'full'):
        if iid in wset:
            inp[iid] = data
print('inputs:', len(inp))
freq = {}
for line in open(W10 + 'e00census.jsonl'):
    r = json.loads(line)
    if r['tag'] in wset and r.get('oB'):
        freq[r['tag']] = r['oB'][0]['freq']

def run_trystats(data):
    e = dict(os.environ, LZMESH_TRYSTATS='1')
    p = subprocess.run([W + 'port_trystats', 'enc', 'e00'], input=data,
                       capture_output=True, env=e)
    return p.stdout, p.stderr.decode()

def run(prog, data):
    p = subprocess.run([prog, 'enc', 'e00'], input=data, capture_output=True)
    return p.stdout

pat = re.compile(r'TRYSTATS q=(\d+) qm=(\d+) used=(\d+) nz=(\d+) data=(\d+) '
                 r'ctot=(\d+) tot=(\d+) bo=(\d+) fo=(\d+) idxsz=(\d+) '
                 r'bitc=([\d,]+) laneb=([\d,]+)')
recs = []
for j, x in enumerate(t2):
    tag = x['tag']
    data = inp[tag]
    out, err = run_trystats(data)
    seen = {}
    for m in pat.finditer(err):
        q = int(m.group(1))
        if q not in seen:
            seen[q] = {
                'q': q, 'qm': int(m.group(2)), 'used': int(m.group(3)),
                'nz': int(m.group(4)), 'data': int(m.group(5)),
                'ctot': int(m.group(6)), 'tot': int(m.group(7)),
                'bo': int(m.group(8)), 'fo': int(m.group(9)),
                'idxsz': int(m.group(10)),
                'bitc': [int(v) for v in m.group(11).split(',')],
                'laneb': [int(v) for v in m.group(12).split(',')]}
    L = x['L']
    o = run(PR + 'oracle_probe', data)
    r = dict(x)
    r['up'] = seen.get(L)
    r['dn'] = seen.get(L - 1)
    r['olen'] = len(o)
    r['plen'] = len(out)
    r['n2'] = sum(1 for v in freq[tag] if v in (1, 2)) if tag in freq else None
    recs.append(r)
    if (j + 1) % 100 == 0:
        print(f'{j+1}/{len(t2)}', flush=True)
pickle.dump(recs, open(W + 't2lane.pkl', 'wb'))
nok = sum(1 for r in recs if r['up'] and r['dn'])
print('both-rungs:', nok)
# port labels via R6b rule
from collections import Counter
c = Counter()
for r in recs:
    if not (r['up'] and r['dn']):
        c['missing'] += 1
        continue
    d0, d1 = r['dn']['data'], r['up']['data']
    down = (d0 <= d1) or (r['n2'] and r['n2'] > 0 and d0 <= d1 + 2)
    pq = 'D' if down else 'U'
    c[(r['oq'], pq)] += 1
print('oracle,port:', dict(c))
