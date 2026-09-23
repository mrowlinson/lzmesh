#!/usr/bin/env python3
"""R11 preview: redrive ALL R10 finding rows (ZA-837 MUT + ZA-47 VALID) vs frozen R11 pair.

Valid-aware (R10 rows include DEC_VALID without mut_idx/vector)."""
import base64, json, os, subprocess
from collections import Counter
R1 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec'
R10 = R1 + '/round10'; R11 = R1 + '/round11'
O = [R11 + '/bin/oracle_probe.frozen']; P = [R11 + '/bin/port_cli.frozen']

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
    for line in open('%s/shard%s/findings.jsonl' % (R10, s)):
        r = json.loads(line)
        rows.append((s, r))
print('R10 finding rows:', len(rows))
c = Counter(); ex = []
for (s, r) in sorted(rows, key=lambda t: (t[1]['check'], t[0])):
    i, sel = r['input'], r['selector']
    m = r.get('mut_idx', 'valid')
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    if m == 'valid':
        data = base64.b64decode(pr['stream_b64'])
    else:
        data = open('%s/shard%s/vectors/%s' % (R10, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    orc, oo = run(O, cs, data, ds); prc, po = run(P, cs, data, ds)
    was = '%s/%s' % (r['bucket'], r['check'])
    if orc == 0 and prc == 0 and oo == po:
        c['was-%s/now-both-ok-equal' % was] += 1
    elif orc == 0 and prc == 0:
        c['was-%s/now-both-ok-DIFF' % was] += 1
        ex.append((s, i, sel, m, 'STILL-DIFF olen=%d plen=%d prefix=%s' % (
            len(oo), len(po), oo[:len(po)] == po)))
    elif orc == 0 and prc == 10:
        c['was-%s/now-ZA' % was] += 1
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
