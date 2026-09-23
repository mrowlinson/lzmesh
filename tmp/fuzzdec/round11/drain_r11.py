#!/usr/bin/env python3
"""R11 drain-identity: removed(R10->R11) == added(R9->R10) 469-set exactly?
+ R10-lineage repros (R10R1/R10R2/R10R3) vs R11 pair."""
import base64, json, os, subprocess
R1 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec'
R10 = R1 + '/round10'; R11 = R1 + '/round11'
O = [R11 + '/bin/oracle_probe.frozen']; P = [R11 + '/bin/port_cli.frozen']

def run(argv, sel, data, ds):
    e = dict(os.environ, DECODE_SIZE=str(ds))
    p = subprocess.run(argv + ['dec', sel], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                       timeout=120, env=e)
    return (p.returncode, p.stdout)

def load(d):
    out = {}
    for s in ['%02d' % i for i in range(8)]:
        for line in open('%s/shard%s/findings.jsonl' % (d, s)):
            r = json.loads(line)
            out[(s, r['input'], r['selector'], r.get('mut_idx', 'valid'))] = r
    return out

r10 = load(R10); r11 = load(R11)
removed = set(r10) - set(r11)
added10 = set()
for line in open(R10 + '/added_r10.txt'):
    p = line.split()
    m = p[3][2:]
    m = int(m) if m != 'valid' else 'valid'
    added10.add((p[0], p[1], p[2], m))
print('removed=%d added10=%d removed-minus-added=%d added-minus-removed=%d' % (
    len(removed), len(added10), len(removed - added10), len(added10 - removed)))
for k in sorted(removed - added10, key=str)[:10]:
    print('  REMOVED-NOT-IN-ADDED', k)
for k in sorted(added10 - removed, key=str)[:10]:
    print('  ADDED-NOT-REMOVED', k)

print('--- R10 lineage vs R11 pair ---')
mani10 = json.load(open(R10 + '/repros/manifest.json'))
for m in mani10:
    data = open(R10 + '/repros/' + m['file'], 'rb').read()
    ds = m['raw_len'] + 1024
    cs = m['selector'].split('x')[-1]
    orc, oo = run(O, cs, data, ds); prc, po = run(P, cs, data, ds)
    now = 'o=%s/p=%s' % ({0: 'ok', 10: 'ref'}.get(orc, orc),
                         {0: 'ok', 10: 'ref'}.get(prc, prc))
    if orc == 0 and prc == 0:
        now += ('-EQUAL%dB' % len(oo) if oo == po else '-DIFF')
    print(' %s (%s): was=%s now=%s' % (m['name'], m['file'], m['bucket'], now))
