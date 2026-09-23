#!/usr/bin/env python3
# probe_q7e5.py — E5: skewed-texture s01-regime hunt (ENC screen + map sigs).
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

def tex(kind, n):
    if kind == 'A1B':
        return b'A' * (n - 1) + b'B'
    if kind == 'A1Bhead':
        return b'B' + b'A' * (n - 1)
    if kind == 'A2B':
        return b'A' * (n - 2) + b'B' * 2
    if kind == 'ABC1':
        return b'A' * (n - 2) + b'B' + b'C'
    if kind == 'ABalt1':
        return (b'AB' * ((n // 2) + 1))[:n - 1] + b'C'

sigs = []
for kind in ('A1B', 'A1Bhead', 'A2B', 'ABC1', 'ABalt1'):
    for n in range(85, 116):
        src = tex(kind, n)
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
            sigs.append((kind, n, blob, b, src))
        log('%s n=%d L08=%02x low2=%s nact=%d has11=%s%s' % (
            kind, n, blob[19], low2, nact, has11, flag))
log('s01-signatures: %d' % len(sigs))
for kind, n, blob, b, src in sigs[:3]:
    cap = b['ds'] + 64
    ND[0] += 1
    base_out = dec(blob, SEL['e00'], cap)
    if base_out != src:
        log('%s n=%d RT FAIL' % (kind, n))
        continue
    heads = [21 + 2 * i for i in range(7)]
    for label, fn in (('kill00', lambda x: x & 0xFC),
                      ('tag11', lambda x: (x & 0xFC) | 3)):
        row = []
        for i, h in enumerate(heads):
            m = bytearray(blob)
            m[h] = fn(blob[h])
            row.append('H%d:%s' % (i + 1, V(bytes(m), base_out, SEL['e00'], cap)))
        log('%s n=%d %s: %s' % (kind, n, label, ' '.join(row)))

log('Q7e5 oracle decodes: %d' % ND[0])
open('res_q7e5.txt', 'w').write('\n'.join(out) + '\n')
