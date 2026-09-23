#!/usr/bin/env python3
# probe_q7d2.py — D6: bisect tok edge (100,200] + len/dist edge (200,400].
import sys
sys.path.insert(0, '.')
from o7 import *

ND = [0]
out = []
def log(s):
    out.append(s)
    print(s, flush=True)

def modes_at(n):
    src = q7lcg(n, 8, 7)
    blob = enc(src, SEL['e05'])
    b = walk(blob)[0][0]
    return src, blob, b.get('modes', -1), b

for lo, hi, watch, nm in ((100, 200, 'tok', 'tok-edge'),
                          (200, 400, 'len', 'lendist-edge')):
    seq = []
    for n in range(lo, hi + 1):
        src, blob, m, b = modes_at(n)
        seq.append((n, m, b))
    if watch == 'tok':
        key = lambda m: (m >> 3) & 7
    else:
        key = lambda m: ((m >> 6) & 7, (m >> 9) & 7)
    base = key(seq[0][1])
    edge = next((n for n, m, b in seq if key(m) != base), None)
    log('%s: base=%s edge@%s' % (nm, base, edge))
    if edge:
        for n in (edge - 1, edge):
            src = q7lcg(n, 8, 7)
            blob = enc(src, SEL['e05'])
            ND[0] += 1
            ok, _ = rt(blob, src, SEL['e05'])
            log('  n=%d %s RT=%s' % (n, shape1(blob), ok))

log('Q7d2 oracle decodes: %d' % ND[0])
open('res_q7d2.txt', 'w').write('\n'.join(out) + '\n')
