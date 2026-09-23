#!/usr/bin/env python3
# probe_q7e2.py — E2: true s01-regime (09/51B/N=1) hunt + dist edge + ab50 confirm.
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

def is0951(blob):
    blocks, _, _ = walk(blob)
    if len(blocks) != 1 or blocks[0]['tag'] != 1:
        return None
    b = blocks[0]
    if b['bo'] == 11 and b['fo'] == 40 and blob[11] == 0x09 and len(blob) == 51:
        return b
    return None

# ---- E2-2: screen + classify ----
cands = {'ab50': bytes('ab' * 50, 'ascii'), 'A50B50': b'A' * 50 + b'B' * 50,
         'uc2-100': ucycle(2, 100)}
for n in (90, 95, 105, 110):
    cands['uc2-%d' % n] = ucycle(2, n)
cands['skew2'] = b'A' * 90 + b'B' * 10
N1 = None
for nm, src in cands.items():
    blob = enc(src, SEL['e00'])
    b = is0951(blob)
    if b is None:
        log('%s: not 09/51B (%s)' % (nm, shape1(blob)))
        continue
    cap = b['ds'] + 64
    ND[0] += 1
    base_out = dec(blob, SEL['e00'], cap)
    if base_out != src:
        log('%s: RT FAIL' % nm)
        continue
    heads = [21 + 2 * i for i in range(7)]
    nat = ['%02x' % blob[h] for h in heads]
    row = []
    for h in heads:
        m = bytearray(blob)
        m[h] &= 0xFC
        row.append(V(bytes(m), base_out, SEL['e00'], cap))
    nref = sum(1 for v in row if v == 'REF')
    log('%s: nat=%s kill00=%s R=%d' % (nm, nat, row, nref))
    if nref == 1 and N1 is None:
        N1 = (nm, blob, b, base_out, cap, heads)

if N1:
    nm, blob, b, base_out, cap, heads = N1
    log('N1-regime base: %s' % nm)
    for label, fn in (('tag11', lambda x: (x & 0xFC) | 3),
                      ('tag01', lambda x: (x & 0xFC) | 1),
                      ('tag10', lambda x: (x & 0xFC) | 2)):
        row = []
        for i, h in enumerate(heads):
            m = bytearray(blob)
            m[h] = fn(blob[h])
            row.append('H%d:%s' % (i + 1, V(bytes(m), base_out, SEL['e00'], cap)))
        log('  %s: %s' % (label, ' '.join(row)))
else:
    log('NO N=1-regime 09/51B cell found in screen')

# ---- E2-4: ab50 second-base tag11 (if 09/51B) ----
src = cands['ab50']
blob = enc(src, SEL['e00'])
b = is0951(blob)
if b is not None:
    cap = b['ds'] + 64
    ND[0] += 1
    base_out = dec(blob, SEL['e00'], cap)
    if base_out == src:
        heads = [21 + 2 * i for i in range(7)]
        row = []
        for i, h in enumerate(heads):
            m = bytearray(blob)
            m[h] = (m[h] & 0xFC) | 3
            row.append('H%d:%s' % (i + 1, V(bytes(m), base_out, SEL['e00'], cap)))
        log('ab50 tag11: %s nat=%s' % (' '.join(row),
            ['%02x' % blob[h] for h in heads]))

# ---- E2-3: dist edge bisect (272,400] ----
seq = []
for n in range(272, 401):
    src = q7lcg(n, 8, 7)
    blob = enc(src, SEL['e05'])
    m = walk(blob)[0][0].get('modes', -1)
    seq.append((n, (m >> 9) & 7, blob))
base = seq[0][1]
edge = next((n for n, m4, b in seq if m4 != base), None)
log('dist-edge: base m4=%s edge@%s' % (base, edge))
if edge:
    for n in (edge - 1, edge):
        src = q7lcg(n, 8, 7)
        blob = enc(src, SEL['e05'])
        ND[0] += 1
        ok, _ = rt(blob, src, SEL['e05'])
        log('  n=%d %s RT=%s' % (n, shape1(blob), ok))

log('Q7e2 oracle decodes: %d' % ND[0])
open('res_q7e2.txt', 'w').write('\n'.join(out) + '\n')
