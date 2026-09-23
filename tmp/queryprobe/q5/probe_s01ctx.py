"""probe_s01ctx.py — profile s01-exact-ctx hit (P1-set reproduction + REV-analogs)."""
from o5 import dec, parse_comp, lane_heads
import o5

b = open('mint_s01ctx-n100.bin','rb').read(); raw = open('mint_s01ctx-n100.raw','rb').read()
n = len(raw); p = parse_comp(b)
L0, heads, lanes, flens, payload = lane_heads(b, p)
offs = []; s = 0
for i in range(8): offs.append(p['bo']+s); s += flens[i] if i < 7 else 0
rc0, o0 = dec(0xE00, b, n+16)
out = ['s01ctx n100 len=%d ds=%d L0=%s heads=%s RT=%s' % (
    len(b), p['ds'], L0.hex(), ' '.join('%02x' % h for h in heads), rc0 == n and o0 == raw)]
def V(mods):
    bb = bytearray(b)
    for (o, v) in mods: bb[o] = v
    rc, o = dec(0xE00, bytes(bb), n+16)
    return ('REF', None) if rc == 0 else ('ok', o)
# heads
for k in range(7):
    row = []
    for t in range(4):
        st, o = V([(offs[k+1], (heads[k] & ~3) | t)])
        row.append('R' if st == 'REF' else ('S' if o == raw else 'D'))
    out.append('H%d nat=%02x: 00=%s 01=%s 10=%s 11=%s' % (k+1, heads[k], *row))
# L0[4] subset + L0[8] subset + L0[6] A5 check
for v in [0x02,0x04,0x08,0x10,0x20,0x40,0x80,0x06,0x0c,0x22,0x44,0x88,0xfe,0x01,0x03,0x05,0xff,0x00]:
    st, o = V([(15, v)])
    if st == 'ok': out.append('L04 %02x ok' % v) if False else None
a4 = [v for v in [0x02,0x04,0x08,0x10,0x20,0x40,0x80,0x06,0x0c,0x22,0x44,0x88,0xfe,0x01,0x03,0x05,0xff,0x00] if V([(15,v)])[0]=='ok']
out.append('L0[4] nat=%02x accept=%d: %s' % (b[15], len(a4), ' '.join('%02x' % v for v in a4)))
a8 = [v for v in list(range(16))+list(range(16,32)) if V([(19,v)])[0]=='ok']
out.append('L0[8] nat=%02x accept=%d lo=%s hi1=%s' % (b[19], len(a8),
    ''.join('%x' % v for v in range(16) if v in a8), ''.join('%x' % (v & 15) for v in range(16,32) if v in a8)))
a6 = [v for v in [0x01,0x02,0x04,0x08,0x10,0x20,0x40,0x80,0x00,0x03,0x06,0xff] if V([(17,v)])[0]=='ok']
out.append('L0[6] nat=%02x accept=%d: %s' % (b[17], len(a6), ' '.join('%02x' % v for v in a6)))
# REV-analogs: kill-active (s01/s04/s09/s15/s07sp-class) + L0[8]->00 (s02-class)
act = [k for k in range(7) if V([(offs[k+1], heads[k] & ~3)])[0] == 'REF' and (heads[k] & 3) != 0]
out.append('actives=%s' % [k+1 for k in act])
if act:
    st, o = V([(offs[act[0]+1], heads[act[0]] & ~3)])
    out.append('REV-analog N-kill H%d->00: %s' % (act[0]+1, st))
st, o = V([(19, 0x00)])
out.append('REV-analog s02 L0[8]->00: %s' % st)
for l in out: print(l, flush=True)
open('res_s01ctx.txt','w').write('\n'.join(out)+'\n')
print('WROTE res_s01ctx.txt decodes=', o5.ORACLE_DECODES)
