#!/usr/bin/env python3
"""R11 REV-8 check: regenerate the 8 R9 REVERSE_ASYM mutants from pools +
stable seeds (decfuzz_r11.seed_rng, no R9 contact) and redrive vs R11 pair.

Keys from FUZZDEC-R10.md triage (allowed read). Expect 8/8 both-refused.
"""
import base64, json, os, subprocess, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec/round11')
from decfuzz_r11 import seed_rng, mutate, OPS
R1 = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/fuzzdec'
R11 = R1 + '/round11'
O = [R11 + '/bin/oracle_probe.frozen']; P = [R11 + '/bin/port_cli.frozen']

REV8 = [('00', 's01-n100-sparse', '0xe00', 13),
        ('01', 's02-n65-sparse', '0xe00', 31),
        ('02', 's04-n63-sparse', '0xe00', 31),
        ('03', 's07-n100-sparse', '0xe00', 39),
        ('03', 's07-n128-period', '0xe00', 13),
        ('04', 's09-n64-sparse', '0xe00', 31),
        ('05', 's11-n256-alphabet', '0xe00', 38),
        ('07', 's15-n64-sparse', '0xe00', 38)]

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

closed = 0
for (s, i, sel, m) in REV8:
    pr = pool[(s, i, sel)]
    stream = base64.b64decode(pr['stream_b64'])
    rng = seed_rng(i, sel, m)
    data = mutate(OPS[m % 18], rng, stream)
    ds = pr['raw_len'] + 1024
    cs = sel.split('x')[-1]
    orc, oo = run(O, cs, data, ds); prc, po = run(P, cs, data, ds)
    ok = (orc == 10 and prc == 10)
    closed += ok
    print('%s %s %s m=%d op=%s raw=%d o=%d p=%d %s' % (
        s, i, sel, m, OPS[m % 18], pr['raw_len'], orc, prc,
        'CLOSED-both-refused' if ok else 'NOT-CLOSED?!!'))
print('REV-8 closed: %d/8' % closed)
