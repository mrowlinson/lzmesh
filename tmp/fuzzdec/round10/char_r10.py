#!/usr/bin/env python3
"""R10 characterization: transitions, REV outputs, R9-pair provenance, prefix proofs."""
import base64, json, os, subprocess
from collections import Counter
R1 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec'
R9 = R1 + '/round9'; R10 = R1 + '/round10'
O6 = [R10 + '/bin/oracle_probe.frozen']; P6 = [R10 + '/bin/port_cli.frozen']
O5 = [R9 + '/bin/oracle_probe.frozen']; P5 = [R9 + '/bin/port_cli.frozen']

def run(argv, sel, data, ds, timeout=120):
    e = dict(os.environ, DECODE_SIZE=str(ds))
    p = subprocess.run(argv + ['dec', sel], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       timeout=timeout, env=e)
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

r5 = load(R9); r6 = load(R10)

# (1) bucket-transition matrix on carried keys
trans = Counter()
for k in set(r5) & set(r6):
    trans[(r5[k]['bucket'], r6[k]['bucket'])] += 1
print('--- carried-key transitions (R9->R10) ---')
for k, c in trans.most_common():
    print('%6d %s -> %s' % (c, k[0], k[1]))

# (3) ALL R10 REV rows: R10-port plen + R9-port rc
revkeys = [k for k, r in r6.items() if r['bucket'] == 'REVERSE_ASYM']
print('R10 REV rows:', len(revkeys))
plen_rel = Counter(); r5rc = Counter()
for (s, i, sel, m) in sorted(revkeys, key=lambda k: (k[0], k[1], k[2], str(k[3]))):
    r = r6[(s, i, sel, m)]
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R10, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    rc6, po6 = run(P6, cs, data, ds)
    rc5, po5 = run(P5, cs, data, ds)
    r5rc[rc5] += 1
    if rc6 != 0:
        plen_rel['R10port-nonOK-rc%d' % rc6] += 1
        continue
    L = len(po6); raw = pr['raw_len']
    if L == raw:
        plen_rel['plen==raw'] += 1
    elif L == 1024:
        plen_rel['plen==1024'] += 1
    elif L < raw:
        plen_rel['plen<raw-other'] += 1
    else:
        plen_rel['plen>raw(len=%d,raw=%d)' % (L, raw)] += 1
print('REV R10-port plen:', dict(plen_rel))
print('REV R9-port rc:', dict(r5rc))

# (2/5) DIFF sample: R9-pair provenance + R10 prefix proof
import random
diffkeys = [k for k, r in r6.items() if r['bucket'] == 'DEC_DIFF']
random.Random(42).shuffle(diffkeys)
sample = diffkeys[:60]
prov = Counter(); prefix = Counter(); ex = []
for (s, i, sel, m) in sample:
    r = r6[(s, i, sel, m)]
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R10, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    o5, oo5 = run(O5, cs, data, ds); p5, po5 = run(P5, cs, data, ds)
    if o5 == 0 and p5 == 0 and oo5 == po5:
        prov['R9-both-ok-equal'] += 1
    else:
        prov['R9-o%d/p%d%s' % (o5, p5, '-DIFF' if (o5 == 0 and p5 == 0) else '')] += 1
    o6, oo6 = run(O6, cs, data, ds); p6, po6 = run(P6, cs, data, ds)
    if p6 == 0 and o6 == 0 and oo6[:len(po6)] == po6:
        prefix['port-is-oracle-prefix'] += 1
    else:
        prefix['NOT-prefix'] += 1
        ex.append((s, i, sel, m, len(oo6), len(po6)))
print('DIFF60 R9-provenance:', dict(prov))
print('DIFF60 R10-prefix:', dict(prefix))
for e in ex:
    print('  NONPREFIX', e)

# (4) odd DIFFs (non-append/dup ops): full detail
print('--- odd DIFFs ---')
for k in sorted(diffkeys, key=lambda k: (k[0], k[1], k[2], str(k[3]))):
    r = r6[k]
    if r['mut'] in ('append_garbage', 'dup_concat'):
        continue
    (s, i, sel, m) = k
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R10, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    o6, oo6 = run(O6, cs, data, ds); p6, po6 = run(P6, cs, data, ds)
    o5, oo5 = run(O5, cs, data, ds); p5, po5 = run(P5, cs, data, ds)
    pre = (o6 == 0 and p6 == 0 and oo6[:len(po6)] == po6)
    print(' %s %s %s m=%s op=%s raw=%d R10:o%d/%dB p%d/%dB prefix=%s R9:o%d/p%d%s' % (
        s, i, sel, m, r['mut'], pr['raw_len'], o6, len(oo6), p6, len(po6), pre,
        o5, p5, ('-DIFF' if (o5 == 0 and p5 == 0 and oo5 != po5) else '')))

# (5) ZA spot: R10-port still refuses, oracle still ok (10 smallest)
print('--- ZA spot re-probe (10 smallest) ---')
zas = sorted([k for k, r in r6.items() if r['bucket'] == 'DEC_ZERO_ASYM'],
             key=lambda k: r6[k].get('mut_len', 9**9))[:10]
for (s, i, sel, m) in zas:
    r = r6[(s, i, sel, m)]
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R10, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    o6, oo6 = run(O6, cs, data, ds); p6, po6 = run(P6, cs, data, ds)
    print(' %s %s %s m=%s op=%s raw=%d o=%d/%dB p=%d %s' % (
        s, i, sel, m, r['mut'], pr['raw_len'], o6, len(oo6), p6,
        'ZA-CONFIRMED' if (o6 == 0 and p6 == 10) else 'MOVED?!!'))
