#!/usr/bin/env python3
"""R10 added-row breakdown + R9-lineage + regression-exhibit repros."""
import base64, hashlib, json, os, subprocess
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

def load(d):
    out = {}
    for s in ['%02d' % i for i in range(8)]:
        for line in open('%s/shard%s/findings.jsonl' % (d, s)):
            r = json.loads(line)
            out[(s, r['input'], r['selector'], r.get('mut_idx', 'valid'))] = r
    return out

r9 = load(R9); r10 = load(R10)
added = sorted(set(r10) - set(r9), key=lambda k: (k[0], k[1], k[2], str(k[3])))
print('ADDED total:', len(added))
print('by check:', Counter(r10[k]['check'] for k in added))
print('by check+sel:', Counter((r10[k]['check'], r10[k]['selector']) for k in added).most_common())
print('by check+op:', Counter((r10[k]['check'], r10[k]['mut']) for k in added).most_common())
fam = Counter()
for k in added:
    fam[k[:3]] += 1
print('families touched:', len(fam))
nwv = sum(1 for f in fam if (f[0], f[1], f[2], 'valid') in set(added))
print('families incl added-valid:', nwv)
print('top families:', fam.most_common(8))
valids = [k for k in added if r10[k]['check'] == 'DEC_VALID']
print('--- ADDED VALID rows (%d) ---' % len(valids))
for k in sorted(valids):
    pr = pool[k[:3]]
    print(' ', k, 'raw=%d stream=%d' % (pr['raw_len'], r10[k]['stream_len']))
with open(R10 + '/added_r10.txt', 'w') as f:
    for k in added:
        r = r10[k]
        f.write('%s %s %s m=%s %s %s raw=%d len=%s\n' % (
            k[0], k[1], k[2], k[3], r['check'], r['mut'],
            pool[k[:3]]['raw_len'], r.get('mut_len', r.get('stream_len'))))
print('wrote added_r10.txt')
av = min(valids, key=lambda k: r10[k]['stream_len'])
am = min([k for k in added if r10[k]['check'] == 'DEC_MUT'],
         key=lambda k: r10[k]['mut_len'])
print('smallest added-VALID:', av, 'stream=%d' % r10[av]['stream_len'])
print('smallest added-MUT:', am, 'mut_len=%d' % r10[am]['mut_len'])

# R9R1/R9R2 lineage: redrive R9 repro vectors vs R10 pair
print('--- R9 lineage vs R10 pair ---')
mani9 = json.load(open(R9 + '/repros/manifest.json'))
for m in mani9:
    data = open(R9 + '/repros/' + m['file'], 'rb').read()
    ds = m['raw_len'] + 1024
    cs = m['selector'].split('x')[-1]
    orc, oo = run(O, cs, data, ds); prc, po = run(P, cs, data, ds)
    now = 'o=%s/p=%s' % ({0: 'ok', 10: 'ref'}.get(orc, orc),
                         {0: 'ok', 10: 'ref'}.get(prc, prc))
    if orc == 0 and prc == 0:
        now += ('-EQUAL' if oo == po else '-DIFF')
    print(' %s (%s): was=%s now=%s' % (m['name'], m['file'], m['bucket'], now))

# R10 repros: smallest added-VALID + smallest added-MUT
RD = R10 + '/repros'; os.makedirs(RD, exist_ok=True)

def getvec(k):
    r = r10[k]
    if 'vector' in r:
        return open('%s/shard%s/vectors/%s' % (R10, k[0], r['vector']), 'rb').read()
    return base64.b64decode(pool[k[:3]]['stream_b64'])

mani = []
for name, k in (('R10R1-newza-valid', av), ('R10R2-newza-mut', am)):
    r = r10[k]; pr = pool[k[:3]]; raw = pr['raw_len']; ds = raw + 1024
    data = getvec(k)
    fn = '%s-%s-%s-m%s.bin' % (name, k[1], k[2], k[3])
    open(RD + '/' + fn, 'wb').write(data)
    cs = k[2].split('x')[-1]
    orc, oo = run(O, cs, data, ds); prc, po = run(P, cs, data, ds)
    got = 'oracle=%s port=%s%s' % ({0: 'ok', 10: 'refused'}.get(orc, 'rc%d' % orc),
                                   {0: 'ok', 10: 'refused'}.get(prc, 'rc%d' % prc),
                                   (' olen=%d' % len(oo)) if orc == 0 else '')
    meta = dict(name=name, file=fn, shard=k[0], input=k[1], selector=k[2],
                mut=r['mut'], mut_idx=k[3], raw_len=raw, stream_len=len(data),
                sha16=hashlib.sha256(data).hexdigest()[:16],
                head=data[:24].hex(), bucket=r['bucket'], verify=got)
    json.dump(meta, open(RD + '/' + fn + '.meta', 'w'), indent=2)
    mani.append(meta)
    print('%s raw=%d len=%d %s' % (name, raw, len(data), got))
json.dump(mani, open(RD + '/manifest.json', 'w'), indent=2)
print('repros in', RD)
