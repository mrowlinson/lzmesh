#!/usr/bin/env python3
# probe_q7d.py — (d) R-081 BISECTION COMPLETION: (k,g,n) gate + tok edges +
# lane per-u edges u>26 + PRNG calibration.
import sys
sys.path.insert(0, '.')
from o7 import *

ND = [0]
def DEC(blob, src, sel):
    ND[0] += 1
    return rt(blob, src, sel)

out = []
def log(s):
    out.append(s)
    print(s, flush=True)

def ishuf(blob):
    blocks, _, _ = walk(blob)
    return len(blocks) == 1 and blocks[0]['tag'] == 1 and blocks[0].get('m1') == 2

def gvals(k, g):
    """k distinct values spanning exactly g bitmap groups of 8."""
    vals = []
    per = (k + g - 1) // g
    v = 11
    for grp in range(g):
        base = 8 * grp + 3
        for j in range(per):
            if len(vals) >= k:
                break
            vals.append((base + j) & 0xFF)
    return vals

def kgsrc(k, g, n):
    vals = gvals(k, g)
    return bytes(vals[i % k] for i in range(n))

# ---- D1: (k,g) joint gate at fixed n ----
log('== D1 (k,g) gate e00 n=51,60 ==')
for n in (51, 60):
    for k in (2, 3, 4, 5, 6, 8):
        row = []
        for g in sorted(set([1, 2, min(k, 4), k])):
            src = kgsrc(k, g, n)
            blob = enc(src, SEL['e00'])
            ok, _ = DEC(blob, src, SEL['e00'])
            row.append('g%d:%s%s' % (g, 'H' if ishuf(blob) else 'R', '' if ok else '!'))
        log('n=%d k=%d %s' % (n, k, ' '.join(row)))

# ---- D2: K(n) curve, g=1 (Q4a-texture class) ----
log('== D2 K(n) e00 g=1 ==')
for n in (42, 45, 48, 51, 55, 60, 65, 70):
    row = []
    for k in (2, 3, 4, 5, 6, 8):
        src = kgsrc(k, 1, n)
        blob = enc(src, SEL['e00'])
        ok, _ = DEC(blob, src, SEL['e00'])
        row.append('k%d:%s%s' % (k, 'H' if ishuf(blob) else 'R', '' if ok else '!'))
    log('n=%d %s' % (n, ' '.join(row)))

# ---- D3: tok/len/dist edges (modes census over n) ----
log('== D3 modes census e05 (seek m2/m3/m4=2) ==')
for name, fn in (('lcg8', lambda n: q7lcg(n, 8, 7)),
                 ('lorem', lorem),
                 ('word', wordcycle)):
    for n in (100, 200, 400, 600, 800, 1000, 1500, 2000, 3000, 4000):
        src = fn(n)
        blob = enc(src, SEL['e05'])
        ok, _ = DEC(blob, src, SEL['e05'])
        log('%s n=%d %s RT=%s' % (name, n, shape1(blob), ok))
log('== D3b census-analog n=2047 e01/e05 ==')
for sel in ('e01', 'e05'):
    src = q7lcg(2047, 8, 7)
    blob = enc(src, SEL[sel])
    ok, _ = DEC(blob, src, SEL[sel])
    log('%s n=2047 %s RT=%s' % (sel, shape1(blob), ok))

# ---- D4: lane per-u RAW->COMP edges u>26 ----
log('== D4 lane periodic edges u32/48/64 e05 ==')
for u in (32, 48, 64):
    seq = []
    for n in range(40, 160):
        src = ucycle(u, n)
        blob = enc(src, SEL['e05'])
        blocks, _, _ = walk(blob)
        t = 'RAW' if blocks[0]['tag'] == 0 else ('HUF' if blocks[0].get('m1') == 2 else 'COMP')
        seq.append((n, t))
    trans = [(seq[i-1], seq[i]) for i in range(1, len(seq)) if seq[i][1] != seq[i-1][1]]
    first = next((n for n, t in seq if t != 'RAW'), None)
    last = next((n for n, t in reversed(seq) if t == 'RAW' and (first is None or n < first)), None)
    rts = ''
    if last and first:
        s0, s1 = ucycle(u, last), ucycle(u, first)
        ok0, _ = DEC(enc(s0, SEL['e05']), s0, SEL['e05'])
        ok1, _ = DEC(enc(s1, SEL['e05']), s1, SEL['e05'])
        rts = ' RT=%s/%s %s' % (ok0, ok1, shape1(enc(s1, SEL['e05'])))
    log('u=%d lastRAW=%s firstCOMP=%s ntrans=%d%s' % (u, last, first, len(trans), rts))

# ---- D5: PRNG calibration (q7lcg-u8 onset vs Q6-lcg family) ----
log('== D5 q7lcg-u8 onset e05 n50..80 ==')
prev = None
for n in range(50, 81):
    src = q7lcg(n, 8, 7)
    blob = enc(src, SEL['e05'])
    c = 'HUF' if ishuf(blob) else shape1(blob).split()[0]
    if c != prev:
        ok, _ = DEC(blob, src, SEL['e05'])
        log('n=%d %s %s RT=%s' % (n, c, shape1(blob), ok))
        prev = c

log('Q7d oracle decodes: %d' % ND[0])
open('res_q7d.txt', 'w').write('\n'.join(out) + '\n')
