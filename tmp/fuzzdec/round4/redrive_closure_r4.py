#!/usr/bin/env python3
"""R4 closure: redrive R3-only finding rows vs frozen R4 pair; prove agreement."""
import base64, json, os, subprocess
from collections import Counter
R1 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec'
R3 = R1 + '/round3'; R4 = R1 + '/round4'
O = [R4 + '/bin/oracle_probe.frozen']; P = [R4 + '/bin/port_cli.frozen']

def run(argv, sel, data, ds):
    e = dict(os.environ, DECODE_SIZE=str(ds))
    p = subprocess.run(argv + ['dec', sel], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       timeout=120, env=e)
    return (p.returncode, p.stdout)

pool = {}
for s in ['%02d' % i for i in range(8)]:
    for line in open('%s/shard%s.pool.jsonl' % (R1, s)):
        r = json.loads(line)
        pool[(s, r['input'], r['selector'])] = r

def load(rounddir):
    out = {}
    for s in ['%02d' % i for i in range(8)]:
        for line in open('%s/shard%s/findings.jsonl' % (rounddir, s)):
            r = json.loads(line)
            out[(s, r['input'], r['selector'], r.get('mut_idx', 'valid'))] = r
    return out

r3 = load(R3); r4 = load(R4)
todo = sorted(set(r3) - set(r4), key=lambda k: (k[0], k[1], k[2], str(k[3])))
print('R3-only rows to redrive:', len(todo))
c = Counter(); ex = []
for (s, i, sel, m) in todo:
    r = r3[(s, i, sel, m)]
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    if m == 'valid':
        data = base64.b64decode(pr['stream_b64'])
    else:
        data = open('%s/shard%s/vectors/%s' % (R3, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    orc, oo = run(O, cs, data, ds); prc, po = run(P, cs, data, ds)
    was = '%s/%s' % (r['bucket'], r['check'])
    if orc == 0 and prc == 0 and oo == po:
        c['was-%s/now-both-ok-equal' % was] += 1
    elif orc == 10 and prc == 10:
        c['was-%s/now-both-refused' % was] += 1
    elif orc == 0 and prc == 0:
        c['was-%s/now-DIFF?!!' % was] += 1
        ex.append(((s, i, sel, m), 'DIFF olen=%d plen=%d' % (len(oo), len(po))))
    else:
        c['was-%s/now-o%d/p%d' % (was, orc, prc)] += 1
        ex.append(((s, i, sel, m), 'o%d/p%d' % (orc, prc)))
print(dict(c))
for e in ex[:30]:
    print('EX', e)
