#!/usr/bin/env python3
# probe_q7b.py — (b) C2-vs-C4 TEXTURE mechanism + k-gate direct tests.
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

def novel(R, base=0x40):
    return bytes(((base + i) & 0xFF) for i in range(R))

def cell(src, sel, rt_all=True):
    blob = enc(src, sel)
    s = shape1(blob)
    ok = None
    if rt_all:
        ok, _ = DEC(blob, src, sel)
    return blob, s, ok

# ---- B1: C2 repro (ucycle8,60 + novel trail) ----
log('== B1 C2 novel-trail e05 (expect ALL COMP non-HUF) ==')
core = ucycle(8, 60)
for R in range(0, 25):
    src = core + novel(R)
    blob, s, ok = cell(src, SEL['e05'])
    if R in (0, 6, 14, 16, 24) or not s.startswith('COMP') or 'm=' in s and ', lic=' in s:
        pass
    log('R=%d %s RT=%s' % (R, s, ok))

# ---- B2: C2b repro (cycling trail i%8) ----
log('== B2 C2b cycling-trail e05 (Q6: R7/litc15 HUF47B, R9+ absorb) ==')
for R in range(0, 17):
    src = core + bytes(i % 8 for i in range(R))
    blob, s, ok = cell(src, SEL['e05'])
    log('R=%d %s RT=%s' % (R, s, ok))

# ---- B3: C4-analog (lead12 + body30 + novel trail) ----
log('== B3 C4 lead12+body30+novel e05 (Q4b: litc12..18, absorb R12+) ==')
lead = bytes(0x20 + i for i in range(12))
body = bytes([0x41]) * 30
for R in range(0, 25):
    src = lead + body + novel(R, 0x60)
    blob, s, ok = cell(src, SEL['e05'])
    log('R=%d %s RT=%s' % (R, s, ok))

# ---- B4: C4 + cycling trail (low-k trail on C4 core?) ----
log('== B4 C4 + cycling-trail(lead-vals) e05 ==')
for R in range(0, 17):
    src = lead + body + bytes(0x20 + (i % 12) for i in range(R))
    blob, s, ok = cell(src, SEL['e05'])
    log('R=%d %s RT=%s' % (R, s, ok))

# ---- B5: e00 k-sweep at fixed n (Test4 multi-distinct edge) ----
log('== B5 e00 k-sweep n=51 (T5 case) + n=60 ==')
for n in (51, 60):
    flips = []
    prev = None
    for k in range(2, n + 1):
        src = kcycle(k, n)
        blob, s, ok = cell(src, SEL['e00'])
        c = 'HUF' if s.startswith('COMP') and ' lic=' in s and blob and walk(blob)[0][0].get('m1') == 2 else ('RAW' if s.startswith('RAW') else 'COMP')
        if c != prev:
            flips.append((k, c, s, ok))
            prev = c
    for k, c, s, ok in flips:
        log('n=%d k=%d %s %s RT=%s' % (n, k, c, s, ok))

# ---- B6: C2 core-length variants ----
log('== B6 core-len variants + novel R8 e05 ==')
for L in (40, 60, 80, 100):
    src = ucycle(8, L) + novel(8)
    blob, s, ok = cell(src, SEL['e05'])
    log('L=%d %s RT=%s' % (L, s, ok))

log('Q7b oracle decodes: %d' % ND[0])
open('res_q7b.txt', 'w').write('\n'.join(out) + '\n')
