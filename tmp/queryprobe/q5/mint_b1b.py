"""mint_b1b.py — mint P1-B1 shapes (tok C0-class + L@11) via sparse/runR texs."""
from o5 import enc, dec, parse_comp
import o5

def sp(n, k, bg=0x00):
    o = bytearray([bg])*n
    for i in range(0, n, k): o[i] = (i % 251) + 1
    return bytes(o)
def one(n, j, v=0x01, bg=0x00):
    o = bytearray([bg])*n; o[j % n] = v; return bytes(o)
def runR(n, r, v=0x41):
    return bytes([v])*(n-r) + bytes(65+((n-r+i) % 5) for i in range(r))
def lead(n, L=3):
    return bytes(65+i for i in range(L)) + bytes([0x41])*(n-L)

CANDS = []
for n in [31, 32, 33, 65, 255, 256, 257, 512, 513]:
    for k in (5, 8, 13, 17): CANDS.append(('sp%d' % k, sp(n, k)))
    CANDS.append(('sp8ff', sp(n, 8, 0xFF)))
    for j in (0, 1, 2, n//2, n-2, n-1): CANDS.append(('one%d' % j, one(n, j)))
    for r in (1, 2, 3, 5, 9): CANDS.append(('runR%d' % r, runR(n, r)))
    for L in (1, 3, 5): CANDS.append(('lead%d' % L, lead(n, L)))
hits = []
for (tname, raw) in CANDS:
    n = len(raw)
    for sel in (0xE05, 0xE09, 0xE01):
        b = enc(sel, raw)
        p = parse_comp(b)
        if 'err' in p: continue
        if p['bo'] == p['fo'] and p['dc'] == 0 and p['m'][0] != 2 and len(b) > 10 and (b[10] & 0xE0) == 0xC0:
            rc, o = dec(sel, b, n+16)
            ok = (rc == n and o == raw)
            L = b[11]; Lx = (b[12] | (b[13] << 8)) if L == 0xFF else -1
            print('HIT %s sel=%s n=%d len=%d bo=fo=%d ds=%d modes=%04x tc=%d lc=%d litc=%d b10=%02x L=%s Lx=%s RT=%s' % (
                tname, hex(sel), n, len(b), p['bo'], p['ds'], p['modes'],
                p['tc'], p['lc'], p['litc'], b[10], hex(L), hex(Lx), ok), flush=True)
            tag = 'b1b_%s-n%d-%s-%dB' % (tname, n, hex(sel), len(b))
            open('mint_%s.bin' % tag, 'wb').write(b)
            open('mint_%s.raw' % tag, 'wb').write(raw)
            hits.append(tag)
print('hits=%d decodes=%d encodes=%d' % (len(hits), o5.ORACLE_DECODES, o5.ORACLE_ENCODES))
