#!/usr/bin/env python3
"""R4 characterization: transitions, REV outputs, R3-pair provenance, prefix proofs."""
import base64, json, os, subprocess
from collections import Counter
R1 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec'
R3 = R1 + '/round3'; R4 = R1 + '/round4'
O4 = [R4 + '/bin/oracle_probe.frozen']; P4 = [R4 + '/bin/port_cli.frozen']
O3 = [R3 + '/bin/oracle_probe.frozen']; P3 = [R3 + '/bin/port_cli.frozen']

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

r3 = load(R3); r4 = load(R4)

# (1) bucket-transition matrix on carried keys
trans = Counter()
for k in set(r3) & set(r4):
    trans[(r3[k]['bucket'], r4[k]['bucket'])] += 1
print('--- carried-key transitions (R3->R4) ---')
for k, c in trans.most_common():
    print('%6d %s -> %s' % (c, k[0], k[1]))

# (3) ALL R4 REV rows: R4-port plen + R3-port rc
revkeys = [k for k, r in r4.items() if r['bucket'] == 'REVERSE_ASYM']
print('R4 REV rows:', len(revkeys))
plen_rel = Counter(); r3rc = Counter(); revpre = Counter()
for (s, i, sel, m) in sorted(revkeys, key=lambda k: (k[0], k[1], k[2], str(k[3]))):
    r = r4[(s, i, sel, m)]
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R4, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    rc4, po4 = run(P4, cs, data, ds)
    rc3, po3 = run(P3, cs, data, ds)
    r3rc[rc3] += 1
    if rc4 != 0:
        plen_rel['R4port-nONok-rc%d' % rc4] += 1
        continue
    L = len(po4); raw = pr['raw_len']
    if L == raw:
        plen_rel['plen==raw'] += 1
    elif L == 1024:
        plen_rel['plen==1024'] += 1
    elif L < raw:
        plen_rel['plen<raw-other'] += 1
    else:
        plen_rel['plen>raw(len=%d,raw=%d)' % (L, raw)] += 1
print('REV R4-port plen:', dict(plen_rel))
print('REV R3-port rc:', dict(r3rc))

# (2/5) DIFF sample: R3-pair provenance + R4 prefix proof
import random
diffkeys = [k for k, r in r4.items() if r['bucket'] == 'DEC_DIFF']
random.Random(42).shuffle(diffkeys)
sample = diffkeys[:60]
prov = Counter(); prefix = Counter(); ex = []
for (s, i, sel, m) in sample:
    r = r4[(s, i, sel, m)]
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R4, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    o3, oo3 = run(O3, cs, data, ds); p3, po3 = run(P3, cs, data, ds)
    if o3 == 0 and p3 == 0 and oo3 == po3:
        prov['R3-both-ok-equal'] += 1
    else:
        prov['R3-o%d/p%d%s' % (o3, p3, '-DIFF' if (o3 == 0 and p3 == 0) else '')] += 1
    o4, oo4 = run(O4, cs, data, ds); p4, po4 = run(P4, cs, data, ds)
    if p4 == 0 and o4 == 0 and oo4[:len(po4)] == po4:
        prefix['port-is-oracle-prefix'] += 1
    else:
        prefix['NOT-prefix'] += 1
        ex.append((s, i, sel, m, len(oo4), len(po4)))
print('DIFF60 R3-provenance:', dict(prov))
print('DIFF60 R4-prefix:', dict(prefix))
for e in ex:
    print('  NONPREFIX', e)

# (4) odd DIFFs (non-append/dup ops): full detail
print('--- odd DIFFs ---')
for k in sorted(diffkeys, key=lambda k: (k[0], k[1], k[2], str(k[3]))):
    r = r4[k]
    if r['mut'] in ('append_garbage', 'dup_concat'):
        continue
    (s, i, sel, m) = k
    pr = pool[(s, i, sel)]; ds = pr['raw_len'] + 1024
    data = open('%s/shard%s/vectors/%s' % (R4, s, r['vector']), 'rb').read()
    cs = sel.split('x')[-1]
    o4, oo4 = run(O4, cs, data, ds); p4, po4 = run(P4, cs, data, ds)
    o3, oo3 = run(O3, cs, data, ds); p3, po3 = run(P3, cs, data, ds)
    pre = (o4 == 0 and p4 == 0 and oo4[:len(po4)] == po4)
    print(' %s %s %s m=%s op=%s raw=%d R4:o%d/%dB p%d/%dB prefix=%s R3:o%d/p%d%s' % (
        s, i, sel, m, r['mut'], pr['raw_len'], o4, len(oo4), p4, len(po4), pre,
        o3, p3, ('-DIFF' if (o3 == 0 and p3 == 0 and oo3 != po3) else '')))
