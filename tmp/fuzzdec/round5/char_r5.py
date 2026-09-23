#!/usr/bin/env python3
"""R5 characterization: transitions, REV outputs, R4-pair provenance, prefix proofs."""
import base64, json, os, subprocess
from collections import Counter
R1 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec'
R4 = R1 + '/round4'; R5 = R1 + '/round5'
O5 = [R5 + '/bin/oracle_probe.frozen']; P5 = [R5 + '/bin/port_cli.frozen']
O4 = [R4 + '/bin/oracle_probe.frozen']; P4 = [R4 + '/bin/port_cli.frozen']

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

r4 = load(R4); r5 = load(R5)

# (1) bucket-transition matrix on carried keys
trans = Counter()
for k in set(r4) & set(r5):
    trans[(r4[k]['bucket'], r5[k]['bucket'])] += 1
print('--- carried-key transitions (R4->R5) ---')
for k, c in trans.most_common():
    print('%6d %s -> %s' % (c, k[0], k[1]))

# (3) ALL R5 REV rows: R5-port plen + R4-port rc
revkeys = [k for k, r in r5.items() if r['bucket'] == 'REVERSE_ASYM']
print('R5 REV rows:', len(revkeys))
plen_rel = Counter(); r3rc = Counter(); revpre = Counter()
for (s, i, sel, m) in sorted(revkeys, key=lambda k: (k[0], k[1], k[2], str(k[3]))):
    r = r5[(s, i, sel, m)]
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R5, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    rc5, po5 = run(P5, cs, data, ds)
    rc4, po4 = run(P4, cs, data, ds)
    r3rc[rc4] += 1
    if rc5 != 0:
        plen_rel['R5port-nONok-rc%d' % rc5] += 1
        continue
    L = len(po5); raw = pr['raw_len']
    if L == raw:
        plen_rel['plen==raw'] += 1
    elif L == 1024:
        plen_rel['plen==1024'] += 1
    elif L < raw:
        plen_rel['plen<raw-other'] += 1
    else:
        plen_rel['plen>raw(len=%d,raw=%d)' % (L, raw)] += 1
print('REV R5-port plen:', dict(plen_rel))
print('REV R4-port rc:', dict(r3rc))

# (2/5) DIFF sample: R4-pair provenance + R5 prefix proof
import random
diffkeys = [k for k, r in r5.items() if r['bucket'] == 'DEC_DIFF']
random.Random(42).shuffle(diffkeys)
sample = diffkeys[:60]
prov = Counter(); prefix = Counter(); ex = []
for (s, i, sel, m) in sample:
    r = r5[(s, i, sel, m)]
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R5, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    o4, oo4 = run(O4, cs, data, ds); p4, po4 = run(P4, cs, data, ds)
    if o4 == 0 and p4 == 0 and oo4 == po4:
        prov['R4-both-ok-equal'] += 1
    else:
        prov['R4-o%d/p%d%s' % (o4, p4, '-DIFF' if (o4 == 0 and p4 == 0) else '')] += 1
    o5, oo5 = run(O5, cs, data, ds); p5, po5 = run(P5, cs, data, ds)
    if p5 == 0 and o5 == 0 and oo5[:len(po5)] == po5:
        prefix['port-is-oracle-prefix'] += 1
    else:
        prefix['NOT-prefix'] += 1
        ex.append((s, i, sel, m, len(oo5), len(po5)))
print('DIFF60 R4-provenance:', dict(prov))
print('DIFF60 R5-prefix:', dict(prefix))
for e in ex:
    print('  NONPREFIX', e)

# (4) odd DIFFs (non-append/dup ops): full detail
print('--- odd DIFFs ---')
for k in sorted(diffkeys, key=lambda k: (k[0], k[1], k[2], str(k[3]))):
    r = r5[k]
    if r['mut'] in ('append_garbage', 'dup_concat'):
        continue
    (s, i, sel, m) = k
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R5, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    o5, oo5 = run(O5, cs, data, ds); p5, po5 = run(P5, cs, data, ds)
    o4, oo4 = run(O4, cs, data, ds); p4, po4 = run(P4, cs, data, ds)
    pre = (o5 == 0 and p5 == 0 and oo5[:len(po5)] == po5)
    print(' %s %s %s m=%s op=%s raw=%d R5:o%d/%dB p%d/%dB prefix=%s R4:o%d/p%d%s' % (
        s, i, sel, m, r['mut'], pr['raw_len'], o5, len(oo5), p5, len(po5), pre,
        o4, p4, ('-DIFF' if (o4 == 0 and p4 == 0 and oo4 != po4) else '')))
