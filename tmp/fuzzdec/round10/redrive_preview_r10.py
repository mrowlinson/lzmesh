#!/usr/bin/env python3
"""R10 preview: redrive ALL R9 finding rows (REV-8 + ZA-417) vs frozen R10 pair."""
import base64, json, os, subprocess
from collections import Counter
R1 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec'
R9 = R1 + '/round9'; R10 = R1 + '/round10'
O = [R10 + '/bin/oracle_probe.frozen']; P = [R10 + '/bin/port_cli.frozen']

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

rows = []
for s in ['%02d' % i for i in range(8)]:
    for line in open('%s/shard%s/findings.jsonl' % (R9, s)):
        r = json.loads(line)
        rows.append((s, r))
print('R9 finding rows:', len(rows))
c = Counter(); ex = []
for (s, r) in sorted(rows, key=lambda t: (t[1]['bucket'], t[0])):
    i, sel, m = r['input'], r['selector'], r['mut_idx']
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R9, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    orc, oo = run(O, cs, data, ds); prc, po = run(P, cs, data, ds)
    was = r['bucket']
    if orc == 0 and prc == 0 and oo == po:
        c['was-%s/now-both-ok-equal' % was] += 1
    elif orc == 0 and prc == 0:
        c['was-%s/now-both-ok-DIFF' % was] += 1
        ex.append((s, i, sel, m, 'STILL-DIFF olen=%d plen=%d prefix=%s' % (
            len(oo), len(po), oo[:len(po)] == po)))
    elif orc == 0 and prc == 10:
        c['was-%s/now-ZA' % was] += 1
        if was != 'DEC_ZERO_ASYM':
            ex.append((s, i, sel, m, 'now-ZA o=ok p=refused'))
    elif orc == 10 and prc == 0:
        c['was-%s/now-REV' % was] += 1
        ex.append((s, i, sel, m, 'now-REV o=refused p=ok plen=%d raw=%d' % (
            len(po), pr['raw_len'])))
    elif orc == 10 and prc == 10:
        c['was-%s/now-both-refused' % was] += 1
    else:
        c['was-%s/now-o%d/p%d' % (was, orc, prc)] += 1
        ex.append((s, i, sel, m, 'o%d/p%d' % (orc, prc)))
print(dict(c))
for e in ex:
    print('EX', e)
