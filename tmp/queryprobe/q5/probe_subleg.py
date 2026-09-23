"""probe_subleg.py — Q1 sub-leg attribution on 9 minted valids (A1 vs A2 vs A3).

Per shape: head low2 sweeps (28) + N kill/add (6) + L0[4] subset (18) +
L0[8] subset (32) = ~84 decodes. Total ~760.
"""
import hashlib
from o5 import enc, dec, parse_comp, lane_heads
import o5

SHAPES = [
 'mint_cyc7-u14-n79-51B',   # 51B 09-led P1-like
 'mint_cyc0-u3-n50-51B',    # 51B 91-led
 'mint_cyc0-u4-n50-51B',    # 51B 41-led
 'mint_cyc0-u5-n58-59B',    # 59B 42-led
 'mint_cyc0-u6-n58-59B',    # 59B 82-led
 'mint_cyc7-u5-n58-59B',    # 59B 42-led var
 'mint_cyc0-u11-n74-75B',   # 75B 0214-led (02 structured?)
 'mint_cyc0-u10-n74-75B',   # 75B 0222-led
 'mint_cyc0-u4-n128-75B',   # 75B 41-led
]
L04_SUB = [0x02,0x04,0x08,0x10,0x20,0x40,0x80, 0x06,0x0c,0x22,0x44,0x88,0xfe,
           0x01,0x03,0x05,0xff, 0x00]
L08_SUB = [0x00+i for i in range(16)] + [0x10+i for i in range(16)]

def head_offsets(b, p):
    L0, heads, lanes, flens, payload = lane_heads(b, p)
    bo = p['bo']
    offs, s = [None]*8, 0
    for i in range(8):
        offs[i] = bo + s
        s += flens[i] if i < 7 else 0
    return L0, heads, offs  # offs[k] = byte offset of Lk head (k>=1)

out = []
for tag in SHAPES:
    b = open(tag+'.bin','rb').read()
    raw = open(tag+'.raw','rb').read()
    n = len(raw)
    p = parse_comp(b)
    L0, heads, offs = head_offsets(b, p)
    rc0, o0 = dec(0xE00, b, n+16)
    assert rc0 == n and o0 == raw, tag
    h0 = hashlib.sha256(o0).hexdigest()[:8]
    out.append('=== %s len=%d ds=%d L0=%s heads=%s sha=%s' % (
        tag, len(b), p['ds'], L0.hex(), ' '.join('%02x'%h for h in heads), h0))
    nat = [(h & 3) for h in heads]
    # 1) head low2 sweeps
    acc = {}
    for k in range(7):
        row = []
        for t in range(4):
            bb = bytearray(b); bb[offs[k+1]] = (heads[k] & ~3) | t
            rc, o = dec(0xE00, bytes(bb), n+16)
            s = 'R' if rc == 0 else ('S' if o == raw else 'D')
            row.append(s)
            acc[(k,t)] = s
        out.append('H%d off=%d nat=%02x tag%d: 00=%s 01=%s 10=%s 11=%s' % (
            k+1, offs[k+1], heads[k], nat[k], row[0], row[1], row[2], row[3]))
    # infer actives: native tag t0 accepts; 00 refuses => active-like
    act = [k for k in range(7) if acc[(k,0)] == 'R' and acc[(k,nat[k])] != 'R']
    inact = [k for k in range(7) if acc[(k,0)] != 'R']
    out.append('inferred actives=%s inact=%s' % ([k+1 for k in act], [k+1 for k in inact]))
    # 2) N kill/add (only if inference clean)
    if act:
        k = act[0]
        bb = bytearray(b); bb[offs[k+1]] = heads[k] & ~3
        rc, o = dec(0xE00, bytes(bb), n+16)
        out.append('KILL-active H%d->00: %s' % (k+1, 'REF' if rc==0 else 'ok'))
        if inact:
            j = inact[0]
            bb2 = bytearray(b); bb2[offs[j+1]] = (heads[j] & ~3) | 1
            rc2, o2 = dec(0xE00, bytes(bb2), n+16)
            out.append('MOVE-active H%d->00 H%d->01: %s' % (k+1, j+1, 'REF' if rc2==0 and True else 'ok'))
            # true move: kill k AND set j
            bb3 = bytearray(b); bb3[offs[k+1]] = heads[k] & ~3; bb3[offs[j+1]] = (heads[j] & ~3) | 1
            rc3, o3 = dec(0xE00, bytes(bb3), n+16)
            out.append('MOVE-both: %s %s' % ('REF' if rc3==0 else 'ok', 'SAME' if o3==raw else 'DIFF' if rc3 else ''))
            # add: keep k, set j->01 (N+1)
            bb4 = bytearray(b); bb4[offs[j+1]] = (heads[j] & ~3) | 1
            rc4, o4 = dec(0xE00, bytes(bb4), n+16)
            out.append('ADD-active H%d->01 (N+1): %s' % (j+1, 'REF' if rc4==0 else 'ok'))
        if len(act) > 1:
            k2 = act[1]
            bb5 = bytearray(b); bb5[offs[k+1]] = heads[k] & ~3; bb5[offs[k2+1]] = heads[k2] & ~3
            rc5, o5o = dec(0xE00, bytes(bb5), n+16)
            out.append('KILL2 H%d,H%d->00: %s' % (k+1, k2+1, 'REF' if rc5==0 else 'ok'))
    # 3) L0[4]@15
    a4ok = []
    for v in L04_SUB:
        bb = bytearray(b); bb[15] = v
        rc, o = dec(0xE00, bytes(bb), n+16)
        if rc: a4ok.append(v)
    out.append('L0[4]@15 nat=%02x accept=%d/18: %s' % (
        b[15], len(a4ok), ' '.join('%02x'%v for v in a4ok)))
    # 4) L0[8]@19
    a8ok = []
    for v in L08_SUB:
        bb = bytearray(b); bb[19] = v
        rc, o = dec(0xE00, bytes(bb), n+16)
        if rc: a8ok.append(v)
    out.append('L0[8]@19 nat=%02x accept=%d/32 lo=%s hi1=%s' % (b[19], len(a8ok),
        ''.join('%x'%v for v in range(16) if v in a8ok),
        ''.join('%x'%(v&15) for v in range(16,32) if v in a8ok)))
    out.append('decodes-so-far=%d' % o5.ORACLE_DECODES)
    print(out[-6], flush=True); print(out[-5], flush=True); print(out[-4], flush=True)
open('res_subleg.txt','w').write('\n'.join(out)+'\n')
print('WROTE res_subleg.txt decodes=', o5.ORACLE_DECODES)
