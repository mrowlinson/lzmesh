#!/usr/bin/env python3
# probe_q7a.py — (a) HIGHER-U onset e00 u>26 + dense-island + T3-4pt.
# ENC free; DEC counted. RT-verify boundaries + samples only.
import sys
sys.path.insert(0, '.')
from o7 import *

ND = [0]
def DEC(blob, src, sel):
    ND[0] += 1
    return rt(blob, src, sel)

def cls(blob):
    blocks, _, _ = walk(blob)
    if len(blocks) != 1:
        return 'MULTI%d' % len(blocks)
    b = blocks[0]
    if b['tag'] == 0:
        return 'RAW'
    if b.get('m1') == 2:
        return 'HUF'
    return 'COMP'

out = []
def log(s):
    out.append(s)
    print(s, flush=True)

# ---- A1: e00 higher-u onset ----
log('== A1 higher-u e00 onset (ucycle) ==')
USMALL = [27, 28, 30, 32, 40, 48, 56, 64]
UBIG = [96, 128, 192, 256]
for u in USMALL + UBIG:
    lo, hi, step = (60, 600, 1) if u <= 64 else (60, 2000, 2)
    seq = []
    for n in range(lo, hi + 1, step):
        src = ucycle(u, n)
        seq.append((n, cls(enc(src, SEL['e00']))))
    # transitions
    trans = []
    for i in range(1, len(seq)):
        if seq[i][1] != seq[i-1][1]:
            trans.append((seq[i-1], seq[i]))
    first_huf = next((n for n, c in seq if c == 'HUF'), None)
    last_raw = next((n for n, c in reversed(seq) if c == 'RAW' and
                     (first_huf is None or n < first_huf)), None)
    # refine big-u around first HUF
    if first_huf is not None and step > 1:
        cand = None
        for n in range(max(lo, first_huf - step), first_huf + 1):
            src = ucycle(u, n)
            if cls(enc(src, SEL['e00'])) == 'HUF':
                cand = n
                break
        if cand is not None:
            first_huf = cand
    # island map near edge (u14 lesson): scan first_huf-10..+20 step1
    island = ''
    if first_huf is not None:
        cells = []
        for n in range(max(8, first_huf - 10), first_huf + 21):
            src = ucycle(u, n)
            cells.append('%d:%s' % (n, cls(enc(src, SEL['e00']))[0]))
        island = ' map=' + ' '.join(cells)
    # RT-verify boundary pair
    rtinfo = ''
    if last_raw and first_huf:
        s0, s1 = ucycle(u, last_raw), ucycle(u, first_huf)
        ok0, _ = DEC(enc(s0, SEL['e00']), s0, SEL['e00'])
        ok1, _ = DEC(enc(s1, SEL['e00']), s1, SEL['e00'])
        b1 = enc(s1, SEL['e00'])
        rtinfo = ' RT(lastRAW=%s firstHUF=%s) %s' % (ok0, ok1, shape1(b1))
    elif first_huf is None:
        n = hi
        s = ucycle(u, n)
        ok, _ = DEC(enc(s, SEL['e00']), s, SEL['e00'])
        rtinfo = ' RT(hi=%s)' % ok
    log('u=%d lastRAW=%s firstHUF=%s ntrans=%d%s%s' % (
        u, last_raw, first_huf, len(trans), rtinfo, island))

# ---- A2: dense-island (audit-R21 S5: e05 u8/u14 n60..130) ----
log('== A2 dense-island e05 ==')
for u in (8, 14):
    bad = []
    ncomp = 0
    for n in range(60, 131):
        src = ucycle(u, n)
        blob = enc(src, SEL['e05'])
        c = cls(blob)
        if c == 'COMP':
            ncomp += 1
        else:
            bad.append((n, c, shape1(blob)))
        if n in (60, 72, 84, 96, 108, 120, 130) or c != 'COMP':
            ok, _ = DEC(blob, src, SEL['e05'])
            if not ok:
                bad.append((n, 'RT-FAIL', ''))
    log('u=%d COMP-nonHUF=%d/71 nonCOMP=%s' % (u, ncomp, bad if bad else 'NONE'))

# ---- A3: T3-4pt secondary (u256 big-n) ----
log('== A3 T3 big-n u256 ==')
for sel in ('e05', 'e00'):
    for seed in (7, 99):
        for n in (2000, 4000):
            src = q7lcg(n, 256, seed)
            blob = enc(src, SEL[sel])
            ok, _ = DEC(blob, src, SEL[sel])
            log('%s seed%d n%d: %s RT=%s' % (sel, seed, n, shape1(blob), ok))

log('Q7a oracle decodes: %d' % ND[0])
open('res_q7a.txt', 'w').write('\n'.join(out) + '\n')
