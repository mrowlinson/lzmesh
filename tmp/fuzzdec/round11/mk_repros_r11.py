#!/usr/bin/env python3
"""Extract R11 repros per remaining class + live-verify vs frozen pair."""
import hashlib, json, os, subprocess
R1 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec'
R10 = R1 + '/round10'; R11 = R1 + '/round11'
O = [R11 + '/bin/oracle_probe.frozen']; P = [R11 + '/bin/port_cli.frozen']
RD = R11 + '/repros'; os.makedirs(RD, exist_ok=True)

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

find = []
for s in ['%02d' % i for i in range(8)]:
    for line in open('%s/shard%s/findings.jsonl' % (R11, s)):
        r = json.loads(line); r['_s'] = s
        find.append(r)

def rawof(r):
    return pool[(r['_s'], r['input'], r['selector'])]['raw_len']

revs = [r for r in find if r['bucket'] == 'REVERSE_ASYM']
zas = [r for r in find if r['bucket'] == 'DEC_ZERO_ASYM']
assert len(find) == len(revs) + len(zas), (len(find), len(revs), len(zas))

picks = {}
# R4R9R10 lineage (carried e00 REV, R3R9->R4R9->R9R1->R11)
picks['R11R1-rev-carried-e00'] = [r for r in revs if (r['_s'], r['input'], r['selector'], r['mut_idx']) ==
                                 ('00', 's01-n100-sparse', '0xe00', 13)][0]
picks['R11R2-za-mut'] = min(zas, key=lambda r: r['mut_len'])

mani = []
for name, r in picks.items():
    s = r['_s']; i, sel, m = r['input'], r['selector'], r['mut_idx']
    pr = pool[(s, i, sel)]; raw = pr['raw_len']; ds = raw + 1024
    data = open('%s/shard%s/vectors/%s' % (R11, s, r['vector']), 'rb').read()
    fn = '%s-%s-%s-m%d.bin' % (name, i, sel, m)
    open(RD + '/' + fn, 'wb').write(data)
    cs = sel.split('x')[-1]
    orc, oo = run(O, cs, data, ds); prc, po = run(P, cs, data, ds)
    if orc == 0 and prc == 0:
        got = 'both-ok ' + ('EQUAL' if oo == po else 'DIFF olen=%d plen=%d prefix=%s' % (
            len(oo), len(po), oo[:len(po)] == po))
    else:
        got = 'oracle=%s port=%s%s' % ({0: 'ok', 10: 'refused'}.get(orc, 'rc%d' % orc),
                                       {0: 'ok', 10: 'refused'}.get(prc, 'rc%d' % prc),
                                       (' plen=%d' % len(po)) if prc == 0 else '')
    meta = dict(name=name, file=fn, shard=s, input=i, selector=sel, mut=r['mut'],
                mut_idx=m, raw_len=raw, stream_len=len(data),
                sha16=hashlib.sha256(data).hexdigest()[:16],
                head=data[:24].hex(), bucket=r['bucket'], verify=got)
    json.dump(meta, open(RD + '/' + fn + '.meta', 'w'), indent=2)
    mani.append(meta)
    print('%s raw=%d len=%d %s' % (name, raw, len(data), got))
json.dump(mani, open(RD + '/manifest.json', 'w'), indent=2)
print('repros in', RD)
