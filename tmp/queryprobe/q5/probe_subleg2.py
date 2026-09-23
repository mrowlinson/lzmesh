"""probe_subleg2.py — closer: positional-vs-count swaps, S7/S8 counts,
S2 bit1 map, FULL L0[4]x1 + L0[8]x3 sweeps. ~1050 decodes."""
from o5 import dec, parse_comp, lane_heads
import o5

def load(tag):
    b = open(tag+'.bin','rb').read(); raw = open(tag+'.raw','rb').read()
    p = parse_comp(b)
    L0, heads, lanes, flens, payload = lane_heads(b, p)
    bo = p['bo']; offs = []; s = 0
    for i in range(8):
        offs.append(bo+s); s += flens[i] if i < 7 else 0
    return b, raw, len(raw), offs, heads

def verdict(tag_b_raw, mods, offs, heads):
    b, raw, n = tag_b_raw
    bb = bytearray(b)
    for (k, t) in mods:
        bb[offs[k]] = (heads[k-1] & ~3) | t
    rc, o = dec(0xE00, bytes(bb), n+16)
    return 'REF' if rc == 0 else ('SAME' if o == raw else 'DIFF')

out = []
# F1: S4 positional vs class-count (native 01x{H5,H6,H7} 11x{H3,H4})
b, raw, n, offs, heads = load('mint_cyc0-u5-n58-59B')
t = (b, raw, n)
out.append('F1 S4 swap H3->01,H5->11: ' + verdict(t, [(3,1),(5,3)], offs, heads))
out.append('F1 S4 swap H4->01,H6->11: ' + verdict(t, [(4,1),(6,3)], offs, heads))
out.append('F1 S4 H3->10: ' + verdict(t, [(3,2)], offs, heads))
out.append('F1 S4 H5->11: ' + verdict(t, [(5,3)], offs, heads))
out.append('F1 S4 H1->11,H3->00: ' + verdict(t, [(1,3),(3,0)], offs, heads))
b5, raw5, n5, offs5, heads5 = load('mint_cyc0-u6-n58-59B')
t5 = (b5, raw5, n5)
out.append('F1 S5 swap H2->01,H6->11: ' + verdict(t5, [(2,1),(6,3)], offs5, heads5))
out.append('F1 S5 H2->10: ' + verdict(t5, [(2,2)], offs5, heads5))
# F2: S7 11-count probes (native 11x{H3..H7}=5)
b7, raw7, n7, offs7, heads7 = load('mint_cyc0-u11-n74-75B')
t7 = (b7, raw7, n7)
out.append('F2 S7 H3->00 (5->4): ' + verdict(t7, [(3,0)], offs7, heads7))
out.append('F2 S7 H1->11 (5->6): ' + verdict(t7, [(1,3)], offs7, heads7))
out.append('F2 S7 H1->11,H3->00 (5->5): ' + verdict(t7, [(1,3),(3,0)], offs7, heads7))
out.append('F2 S7 H2->01 (00->01): ' + verdict(t7, [(2,1)], offs7, heads7))
out.append('F2 S7 H1->01: ' + verdict(t7, [(1,1)], offs7, heads7))
out.append('F2 S7 H3->01: ' + verdict(t7, [(3,1)], offs7, heads7))
# F3: S8 dual-class confirm (native {01,10}x{H2,H3}=2, 11x{H4..H7}=4)
b8, raw8, n8, offs8, heads8 = load('mint_cyc0-u10-n74-75B')
t8 = (b8, raw8, n8)
out.append('F3 S8 H2->00,H1->11 (11:4->5): ' + verdict(t8, [(2,0),(1,3)], offs8, heads8))
out.append('F3 S8 H4->01,H2->11 (11:4->4): ' + verdict(t8, [(4,1),(2,3)], offs8, heads8))
out.append('F3 S8 H4->10,H2->11 (11:4->4): ' + verdict(t8, [(4,2),(2,3)], offs8, heads8))
out.append('F3 S8 H1->11,H2->00,H4->01 (11:4->4,non00:6): ' + verdict(t8, [(1,3),(2,0),(4,1)], offs8, heads8))
# F6: S2 bit1 map (native odds H1=01,H2=11; kill H2 + odd elsewhere)
b2, raw2, n2, offs2, heads2 = load('mint_cyc0-u3-n50-51B')
t2 = (b2, raw2, n2)
out.append('F6 S2 H2->00,H3->11: ' + verdict(t2, [(2,0),(3,3)], offs2, heads2))
out.append('F6 S2 H2->00,H3->01: ' + verdict(t2, [(2,0),(3,1)], offs2, heads2))
out.append('F6 S2 H1->00,H3->11: ' + verdict(t2, [(1,0),(3,3)], offs2, heads2))
out.append('F6 S2 H1->11 (bit1 flip in place): ' + verdict(t2, [(1,3)], offs2, heads2))
out.append('F6 S2 H2->01 (bit1 flip in place): ' + verdict(t2, [(2,1)], offs2, heads2))
for l in out: print(l, flush=True)
print('F1/F2/F3/F6 decodes=', o5.ORACLE_DECODES, flush=True)
# F4: full L0[4] sweep S1
b1, raw1, n1, offs1, heads1 = load('mint_cyc7-u14-n79-51B')
a4 = []
for v in range(256):
    bb = bytearray(b1); bb[15] = v
    rc, o = dec(0xE00, bytes(bb), n1+16)
    if rc: a4.append(v)
out.append('F4 S1 L0[4] FULL n=%d: %s' % (len(a4), ' '.join('%02x' % v for v in a4)))
print(out[-1], flush=True)
# F5: full L0[8] sweeps S1, S2, S4
for tag in ['mint_cyc7-u14-n79-51B', 'mint_cyc0-u3-n50-51B', 'mint_cyc0-u5-n58-59B']:
    b, raw, n, offs, heads = load(tag)
    a8 = []
    for v in range(256):
        bb = bytearray(b); bb[19] = v
        rc, o = dec(0xE00, bytes(bb), n+16)
        if rc: a8.append(v)
    # factor: rows hi, cols lo
    grid = ['F5 %s L0[8] FULL n=%d' % (tag, len(a8))]
    los = sorted(set(v & 15 for v in a8)); his = sorted(set(v >> 4 for v in a8))
    grid.append('los=%s his=%s' % (''.join('%x' % x for x in los), ''.join('%x' % x for x in his)))
    grid.append('vals=' + ' '.join('%02x' % v for v in a8))
    out.extend(grid)
    for g in grid: print(g, flush=True)
open('res_subleg2.txt', 'w').write('\n'.join(out) + '\n')
print('WROTE res_subleg2.txt decodes=', o5.ORACLE_DECODES)
