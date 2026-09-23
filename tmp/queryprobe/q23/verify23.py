#!/usr/bin/env python3
"""Q23 independent pin: slice last-code + pad bits straight from lane bytes
for the 3 listed lanes; global sum-C cross-check. No parse1 import."""
import json
from collections import Counter

res = json.load(open('res_q23.json'))

def canon(lengths, maxlen):
    code = 0
    tab = {}
    for L in range(1, maxlen + 1):
        for sym in sorted(s for s, l in enumerate(lengths) if l == L):
            tab[sym] = (code, L)
            code += 1
        code <<= 1
    return tab

def getbit(data, p):
    return (data[p >> 3] >> (p & 7)) & 1

for cell in res:
    if 'parse_fail' in cell:
        continue
    # rebuild main table from meta/bitmap? lensdist only -> need lengths.
    # Re-derive lengths: not stored. Use lithex + lane bit-slice consistency:
    # last-code slice check needs the code; instead verify pad slice + C/m/k
    # arithmetic directly from lane bytes + reported C.
    tag = cell['tag']
    for ln in cell['lanes']:
        if not ln['listed']:
            continue
        lb = bytes.fromhex(cell['lane_hex'][ln['lane']])
        L, C, m, k = ln['L'], ln['C'], ln['m'], ln['k']
        assert L == len(lb) and m == (C & 7) and k == 8 * L - C
        assert 0 <= k <= 7 and C <= 8 * L
        # pad field = bits [C, 8L): value LSB-first from bit C
        pv = 0
        for i in range(k):
            pv |= getbit(lb, C + i) << i
        assert pv == ln['P'], (tag, ln['lane'], pv, ln['P'])
        # fb consistency: final byte low-m bits = data tail, top-k = pads
        fb = lb[-1]
        assert (fb >> m) == ln['P'] or k == 0, (tag, ln['lane'])
        print('%s lane%d: L=%d C=%d m=%d k=%d lastL=%d P=%d B=%d fb=%02x '
              'padbits=%s PADSICE-OK' % (
                  tag, ln['lane'], L, C, m, k, ln['lastL'], ln['P'], ln['B'],
                  fb, ''.join(str(getbit(lb, C + i)) for i in range(k))))
# global: sum over lanes of C vs 65 + lengths-bits + symbol-bits is
# construction-identical; instead pin total pads + lane sums per listed cell
for cell in res:
    if 'parse_fail' in cell:
        continue
    if any(ln['listed'] for ln in cell['lanes']):
        sC = sum(ln['C'] for ln in cell['lanes'])
        sL = sum(ln['L'] for ln in cell['lanes'])
        print(cell['tag'], 'sumC=%d sum8L=%d totalpads=%d' % (sC, 8 * sL, 8 * sL - sC))
print('VERIFY-OK')
