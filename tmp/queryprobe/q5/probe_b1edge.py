"""probe_b1edge.py — Task-3: B1 edges + B2/B3 exclusion (~90 decodes)."""
from o5 import dec, parse_comp, lane_heads
import o5

out = []
def V(sel, b, n, mods):
    bb = bytearray(b)
    for (o, v) in mods: bb[o] = v
    rc, o = dec(sel, bytes(bb), n+16)
    return ('REF', None) if rc == 0 else ('ok', o)

# --- (b1) bisect @11 (len-extra) edges on single-token run shapes ---
for tag, sel in [('mint_b1_0xe05-n33-v41-23B', 0xE05), ('mint_b1_0xe05-n65-v41-23B', 0xE05)]:
    b = open(tag+'.bin','rb').read(); raw = open(tag+'.raw','rb').read(); n = len(raw)
    p = parse_comp(b)
    out.append('%s hex=%s ds=%d' % (tag, b.hex(), p['ds']))
    nat = b[11]
    # floor: largest refuse below native; cap: smallest refuse above native
    lo, loV = 0, None
    for v in range(nat, -1, -1):
        s, o = V(sel, b, n, [(11, v)])
        if s == 'REF': lo = v; break
        loV = (v, 'SAME' if o == raw else 'DIFF')
    hi = None
    for v in range(nat, 256):
        if v == 0xFF:
            s, o = V(sel, b, n, [(11, v)])  # u32-chain reads footer; measure anyway
            out.append('  @11=FF(u32chain): %s' % s)
            continue
        s, o = V(sel, b, n, [(11, v)])
        if s == 'REF': hi = v; break
    out.append('  nat=@11=%02x(%d) floor-ref=%s lowok=%s cap-ref=%s' % (nat, nat, hex(lo), loV, hex(hi) if hi is not None else 'none-u8'))
    # SAME/DIFF at floor+1, cap-1, native
    for v in sorted(set([nat, lo+1, (hi-1) if hi else 0xFE])):
        s, o = V(sel, b, n, [(11, v)])
        out.append('  @11=%02x: %s %s' % (v, s, ('SAME' if o == raw else 'DIFF') if o is not None else ''))
for l in out: print(l, flush=True)

# --- (b2) C0-token multi-token shape: @11-as-L misfire proof ---
b = open('mint_b1c_sp3A-n512-35B.bin','rb').read(); raw = open('mint_b1c_sp3A-n512-35B.raw','rb').read()
n = len(raw); p = parse_comp(b)
out.append('multitok sp3A-n512-35B ds=%d b10=%02x b11=%02x(hex41=%d) P1range=[508,540]: native-L-in-range=%s' % (
    p['ds'], b[10], b[11], b[11], (508 <= b[11] <= 540)))
s, o = V(0xE05, b, n, [])
out.append('  native: %s (confirms valid despite @11=65 out of P1 range)' % s)
for v in [0x00, 0x01, 0x40, 0x42, 0x80, 0xFE, 0xFF, 0x30]:
    s, o = V(0xE05, b, n, [(11, v)])
    out.append('  @11=%02x: %s %s' % (v, s, ('SAME' if o == raw else 'DIFF') if o is not None else ''))
print(out[-10], flush=True); print(out[-9], flush=True)

# --- (c) B2 data-tolerance: rep-byte@9 + payload byte muts ---
for tag, sel, offs in [('mint_b1_0xe05-n33-v41-23B', 0xE05, [9, 12]),
                       ('mint_b1c_sp3A-n512-35B', 0xE05, [9, 12, 20]),
                       ('mint_cyc7-u14-n79-51B', 0xE00, [12, 20])]:
    b = open(tag+'.bin','rb').read(); raw = open(tag+'.raw','rb').read(); n = len(raw)
    for off in offs:
        acc = []
        for v in [0x00, 0x01, 0x7F, 0x80, 0xFF]:
            if v == b[off]: continue
            s, o = V(sel, b, n, [(off, v)])
            acc.append('%02x:%s%s' % (v, s, '' if o is None else ('=' if o == raw else '~')))
        out.append('B2 %s @%d nat=%02x: %s' % (tag, off, b[off], ' '.join(acc)))
        print(out[-1], flush=True)
# B2 tail-byte on S1 (P1: tails pure data)
b = open('mint_cyc7-u14-n79-51B.bin','rb').read(); raw = open('mint_cyc7-u14-n79-51B.raw','rb').read()
s, o = V(0xE00, b, len(raw), [(22, 0x00)])  # L1[1] tail (nat? heads fd/00/fc..)
out.append('B2 S1 L1-tail@22->00: %s %s' % (s, 'SAME' if o == raw else 'DIFF' if o is not None else ''))
print(out[-1], flush=True)

# --- (c) B3 index: S1 index-bytes + garbage-index; B1-side has no index ---
b = open('mint_cyc7-u14-n79-51B.bin','rb').read(); raw = open('mint_cyc7-u14-n79-51B.raw','rb').read()
n = len(raw)
for off in [35, 36, 37, 38, 39]:
    s, o = V(0xE00, b, n, [(off, b[off] ^ 0xFF)])
    out.append('B3 S1 idx@%d flip: %s' % (off, s))
s, o = V(0xE00, b, n, [(o2, 0x00) for o2 in [35, 36, 37, 38]] + [(39, b[39])])
out.append('B3 S1 idx-zero (ib kept): %s' % s)
s, o = V(0xE00, b, n, [(39, b[39] & 0xF8)])  # ib low3 clear
out.append('B3 S1 ib-low3-clear: %s %s' % (s, 'SAME' if o == raw else 'DIFF' if o is not None else ''))
for l in out[-7:]: print(l, flush=True)

# --- S7 followup: all-00 + H2->11 ---
b7 = open('mint_cyc0-u11-n74-75B.bin','rb').read(); raw7 = open('mint_cyc0-u11-n74-75B.raw','rb').read()
p7 = parse_comp(b7)
L0, heads, lanes, flens, payload = lane_heads(b7, p7)
offs = []; s7 = 0
for i in range(8): offs.append(p7['bo']+s7); s7 += flens[i] if i < 7 else 0
bb = bytearray(b7)
for k in range(1, 8): bb[offs[k]] = heads[k-1] & ~3
rc, o = dec(0xE00, bytes(bb), len(raw7)+16)
out.append('S7 all-00: %s' % ('REF' if rc == 0 else 'ok'))
bb2 = bytearray(b7); bb2[offs[2]] = (heads[1] & ~3) | 3
rc2, o2 = dec(0xE00, bytes(bb2), len(raw7)+16)
out.append('S7 H2->11: %s' % ('REF' if rc2 == 0 else 'ok'))
print(out[-2], flush=True); print(out[-1], flush=True)
open('res_b1edge.txt', 'w').write('\n'.join(out) + '\n')
print('WROTE res_b1edge.txt decodes=', o5.ORACLE_DECODES)
