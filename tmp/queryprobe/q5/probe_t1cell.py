"""probe_t1cell.py — L0[4] subset on T=1 s01ctx-n102 (last A2 cell, 19 decodes)."""
from o5 import dec
import o5
b = open('mint_s01ctx-n102.bin','rb').read(); raw = open('mint_s01ctx-n102.raw','rb').read()
n = len(raw)
rc0, o0 = dec(0xE00, b, n+16)
print('native RT=', rc0 == n and o0 == raw, 'L0=', b[11:21].hex())
a4 = []
for v in [0x02,0x04,0x08,0x10,0x20,0x40,0x80,0x06,0x0c,0x22,0x44,0x88,0xfe,0x01,0x03,0x05,0xff,0x00]:
    rc, o = dec(0xE00, b[:15]+bytes([v])+b[16:], n+16)
    if rc: a4.append(v)
print('T=1 s01ctx L0[4] nat=%02x accept=%d: %s' % (b[15], len(a4), ' '.join('%02x' % v for v in a4)))
print('decodes=', o5.ORACLE_DECODES)
