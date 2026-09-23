#!/usr/bin/env python3
"""R11 characterization: transitions, REV outputs, R10-pair provenance, prefix proofs."""
import base64, json, os, subprocess
from collections import Counter
R1 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec'
R10 = R1 + '/round10'; R11 = R1 + '/round11'
O11 = [R11 + '/bin/oracle_probe.frozen']; P11 = [R11 + '/bin/port_cli.frozen']
O10 = [R10 + '/bin/oracle_probe.frozen']; P10 = [R10 + '/bin/port_cli.frozen']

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

r10 = load(R10); r11 = load(R11)

# (1) bucket-transition matrix on carried keys
trans = Counter()
for k in set(r10) & set(r11):
    trans[(r10[k]['bucket'], r11[k]['bucket'])] += 1
print('--- carried-key transitions (R10->R11) ---')
for k, c in trans.most_common():
    print('%6d %s -> %s' % (c, k[0], k[1]))

# (3) ALL R11 REV rows: R11-port plen + R10-port rc
revkeys = [k for k, r in r11.items() if r['bucket'] == 'REVERSE_ASYM']
print('R11 REV rows:', len(revkeys))
plen_rel = Counter(); r5rc = Counter()
for (s, i, sel, m) in sorted(revkeys, key=lambda k: (k[0], k[1], k[2], str(k[3]))):
    r = r11[(s, i, sel, m)]
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R11, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    rc11, po11 = run(P11, cs, data, ds)
    rc10, po10 = run(P10, cs, data, ds)
    r5rc[rc10] += 1
    if rc11 != 0:
        plen_rel['R10port-nonOK-rc%d' % rc11] += 1
        continue
    L = len(po11); raw = pr['raw_len']
    if L == raw:
        plen_rel['plen==raw'] += 1
    elif L == 1024:
        plen_rel['plen==1024'] += 1
    elif L < raw:
        plen_rel['plen<raw-other'] += 1
    else:
        plen_rel['plen>raw(len=%d,raw=%d)' % (L, raw)] += 1
print('REV R11-port plen:', dict(plen_rel))
print('REV R10-port rc:', dict(r5rc))

# (2/5) DIFF sample: R10-pair provenance + R11 prefix proof
import random
diffkeys = [k for k, r in r11.items() if r['bucket'] == 'DEC_DIFF']
random.Random(42).shuffle(diffkeys)
sample = diffkeys[:60]
prov = Counter(); prefix = Counter(); ex = []
for (s, i, sel, m) in sample:
    r = r11[(s, i, sel, m)]
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R11, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    o10, oo10 = run(O10, cs, data, ds); p10, po10 = run(P10, cs, data, ds)
    if o10 == 0 and p10 == 0 and oo10 == po10:
        prov['R10-both-ok-equal'] += 1
    else:
        prov['R10-o%d/p%d%s' % (o10, p10, '-DIFF' if (o10 == 0 and p10 == 0) else '')] += 1
    o11, oo11 = run(O11, cs, data, ds); p11, po11 = run(P11, cs, data, ds)
    if p11 == 0 and o11 == 0 and oo11[:len(po11)] == po11:
        prefix['port-is-oracle-prefix'] += 1
    else:
        prefix['NOT-prefix'] += 1
        ex.append((s, i, sel, m, len(oo11), len(po11)))
print('DIFF60 R10-provenance:', dict(prov))
print('DIFF60 R11-prefix:', dict(prefix))
for e in ex:
    print('  NONPREFIX', e)

# (4) odd DIFFs (non-append/dup ops): full detail
print('--- odd DIFFs ---')
for k in sorted(diffkeys, key=lambda k: (k[0], k[1], k[2], str(k[3]))):
    r = r11[k]
    if r['mut'] in ('append_garbage', 'dup_concat'):
        continue
    (s, i, sel, m) = k
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R11, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    o11, oo11 = run(O11, cs, data, ds); p11, po11 = run(P11, cs, data, ds)
    o10, oo10 = run(O10, cs, data, ds); p10, po10 = run(P10, cs, data, ds)
    pre = (o11 == 0 and p11 == 0 and oo11[:len(po11)] == po11)
    print(' %s %s %s m=%s op=%s raw=%d R11:o%d/%dB p%d/%dB prefix=%s R10:o%d/p%d%s' % (
        s, i, sel, m, r['mut'], pr['raw_len'], o11, len(oo11), p11, len(po11), pre,
        o10, p10, ('-DIFF' if (o10 == 0 and p10 == 0 and oo10 != po10) else '')))

# (5) ZA spot: R11-port still refuses, oracle still ok (10 smallest)
print('--- ZA spot re-probe (10 smallest) ---')
zas = sorted([k for k, r in r11.items() if r['bucket'] == 'DEC_ZERO_ASYM'],
             key=lambda k: r11[k].get('mut_len', 9**9))[:10]
for (s, i, sel, m) in zas:
    r = r11[(s, i, sel, m)]
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R11, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    o11, oo11 = run(O11, cs, data, ds); p11, po11 = run(P11, cs, data, ds)
    print(' %s %s %s m=%s op=%s raw=%d o=%d/%dB p=%d %s' % (
        s, i, sel, m, r['mut'], pr['raw_len'], o11, len(oo11), p11,
        'ZA-CONFIRMED' if (o11 == 0 and p11 == 10) else 'MOVED?!!'))
