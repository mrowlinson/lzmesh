"""mint_b1.py — mint bo==fo B1-side shapes via runs (encodes free, RT-check hits)."""
from o5 import enc, dec, parse_comp
import o5

RAWLENS = [31, 32, 33, 65, 255, 256, 257, 512, 513]
SELS = [0xE05, 0xE09, 0xE01]
RUNS = [0x00, 0x41, 0xFF]
hits = []
for n in RAWLENS:
    for v in RUNS:
        for sel in SELS:
            raw = bytes([v])*n
            b = enc(sel, raw)
            p = parse_comp(b)
            if 'err' in p: continue
            if p['bo'] == p['fo'] and p['dc'] == 0:
                rc, o = dec(sel, b, n+16)
                ok = (rc == n and o == raw)
                L = b[11] if len(b) > 11 else -1
                Lx = (b[12] | (b[13] << 8)) if L == 0xFF and len(b) > 13 else -1
                print('HIT sel=%s n=%d v=%02x len=%d bo=fo=%d ds=%d modes=%04x m=%s tc=%d lc=%d litc=%d b10=%02x L=%s Lx=%s RT=%s' % (
                    hex(sel), n, v, len(b), p['bo'], p['ds'], p['modes'], p['m'],
                    p['tc'], p['lc'], p['litc'], b[10] if len(b) > 10 else -1,
                    hex(L), hex(Lx), ok), flush=True)
                tag = 'b1_%s-n%d-v%02x-%dB' % (hex(sel), n, v, len(b))
                open('mint_%s.bin' % tag, 'wb').write(b)
                open('mint_%s.raw' % tag, 'wb').write(raw)
                hits.append(tag)
print('hits=%d decodes=%d encodes=%d' % (len(hits), o5.ORACLE_DECODES, o5.ORACLE_ENCODES))
print(hits)
