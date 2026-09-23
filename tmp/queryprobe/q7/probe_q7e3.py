#!/usr/bin/env python3
# probe_q7e3.py — E3: s01-regime (low2/N=1) hunt via L0[8]==02 screen.
import sys
sys.path.insert(0, '.')
from o7 import *

ND = [0]
out = []
def log(s):
    out.append(s)
    print(s, flush=True)

def V(blob, base_out, sel, cap):
    ND[0] += 1
    o = dec(blob, sel, cap)
    if len(o) == 0:
        return 'REF'
    return 'SAME' if o == base_out else 'DIFF'

# wide ENC-only screen (free): 09/51B + L0[8]==0x02
hits = []
for u in (2, 3, 4, 5, 6, 7, 8):
    for n in range(85, 116):
        src = ucycle(u, n)
        blob = enc(src, SEL['e00'])
        blocks, _, _ = walk(blob)
        if len(blocks) != 1 or blocks[0]['tag'] != 1:
            continue
        b = blocks[0]
        if b['bo'] == 11 and b['fo'] == 40 and len(blob) == 51 and blob[11] == 0x09:
            if blob[19] == 0x02:  # L0[8] (Q3 R8R1-ctx key)
                hits.append((u, n, blob, b, src))
log('screen: %d 09/51B/L0[8]=02 hits' % len(hits))
for u, n, blob, b, src in hits[:6]:
    cap = b['ds'] + 64
    ND[0] += 1
    base_out = dec(blob, SEL['e00'], cap)
    if base_out != src:
        log('u=%d n=%d RT FAIL' % (u, n))
        continue
    heads = [21 + 2 * i for i in range(7)]
    nat = ['%02x' % blob[h] for h in heads]
    kills = []
    for h in heads:
        m = bytearray(blob)
        m[h] &= 0xFC
        kills.append(V(bytes(m), base_out, SEL['e00'], cap))
    nref = sum(1 for v in kills if v == 'REF')
    log('u=%d n=%d nat=%s kill=%s R=%d' % (u, n, nat, kills, nref))
    low2 = [blob[h] & 3 for h in heads]
    nact = sum(1 for t in low2 if t in (1, 2))
    has11 = any(t == 3 for t in low2)
    # s01-regime signature: no native 11 + exactly 1 {01,10} + R==1
    if not has11 and nact == 1 and nref == 1:
        log('S01-REGIME HIT u=%d n=%d' % (u, n))
        for label, fn in (('tag11', lambda x: (x & 0xFC) | 3),
                          ('tag01', lambda x: (x & 0xFC) | 1),
                          ('tag10', lambda x: (x & 0xFC) | 2)):
            row = []
            for i, h in enumerate(heads):
                m = bytearray(blob)
                m[h] = fn(blob[h])
                row.append('H%d:%s' % (i + 1, V(bytes(m), base_out, SEL['e00'], cap)))
            log('  %s: %s' % (label, ' '.join(row)))

log('Q7e3 oracle decodes: %d' % ND[0])
open('res_q7e3.txt', 'w').write('\n'.join(out) + '\n')
