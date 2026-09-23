#!/usr/bin/env python3
# probe_q7e4.py — E4: classify ALL 09/51B natives ENC-free, map s01-signatures.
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

sigs = []
for u in (2, 3, 4, 5, 6, 7, 8):
    for n in range(85, 116):
        src = ucycle(u, n)
        blob = enc(src, SEL['e00'])
        blocks, _, _ = walk(blob)
        if len(blocks) != 1 or blocks[0]['tag'] != 1:
            continue
        b = blocks[0]
        if not (b['bo'] == 11 and b['fo'] == 40 and len(blob) == 51 and blob[11] == 0x09):
            continue
        heads = [21 + 2 * i for i in range(7)]
        low2 = [blob[h] & 3 for h in heads]
        nact = sum(1 for t in low2 if t in (1, 2))
        has11 = any(t == 3 for t in low2)
        flag = ''
        if not has11 and nact == 1:
            flag = ' S01-SIG'
            sigs.append((u, n, blob, b, src))
        log('u=%d n=%d L08=%02x low2=%s nact=%d has11=%s%s' % (
            u, n, blob[19], low2, nact, has11, flag))
log('s01-signatures: %d' % len(sigs))
for u, n, blob, b, src in sigs[:3]:
    cap = b['ds'] + 64
    ND[0] += 1
    base_out = dec(blob, SEL['e00'], cap)
    if base_out != src:
        log('u=%d n=%d RT FAIL' % (u, n))
        continue
    heads = [21 + 2 * i for i in range(7)]
    for label, fn in (('kill00', lambda x: x & 0xFC),
                      ('tag11', lambda x: (x & 0xFC) | 3)):
        row = []
        for i, h in enumerate(heads):
            m = bytearray(blob)
            m[h] = fn(blob[h])
            row.append('H%d:%s' % (i + 1, V(bytes(m), base_out, SEL['e00'], cap)))
        log('u=%d n=%d %s: %s' % (u, n, label, ' '.join(row)))

log('Q7e4 oracle decodes: %d' % ND[0])
open('res_q7e4.txt', 'w').write('\n'.join(out) + '\n')
