#!/usr/bin/env python3
# probe_q7e6.py — E6: map no-11 N=2 09/51B cell (A1B n=100).
import sys
sys.path.insert(0, '.')
from o7 import *

ND = [0]
src = b'A' * 99 + b'B'
blob = enc(src, SEL['e00'])
print(shape1(blob), 'led=%02x' % blob[11], flush=True)
cap = 100 + 64
ND[0] += 1
base_out = dec(blob, SEL['e00'], cap)
print('RT=%s' % (base_out == src), flush=True)
heads = [21 + 2 * i for i in range(7)]
print('nat=%s' % ['%02x' % blob[h] for h in heads], flush=True)
for label, fn in (('kill00', lambda x: x & 0xFC),
                  ('tag11', lambda x: (x & 0xFC) | 3),
                  ('tag01', lambda x: (x & 0xFC) | 1),
                  ('tag10', lambda x: (x & 0xFC) | 2)):
    row = []
    for i, h in enumerate(heads):
        m = bytearray(blob)
        m[h] = fn(blob[h])
        ND[0] += 1
        o = dec(bytes(m), SEL['e00'], cap)
        v = 'REF' if len(o) == 0 else ('SAME' if o == base_out else 'DIFF')
        row.append('H%d:%s' % (i + 1, v))
    print('%s: %s' % (label, ' '.join(row)), flush=True)
print('Q7e6 oracle decodes: %d' % ND[0], flush=True)
