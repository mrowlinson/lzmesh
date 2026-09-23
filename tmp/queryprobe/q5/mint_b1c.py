"""mint_b1c.py — self-owned sparse/run fuzz to mint R10-lens B1 shapes (e05).

Filter: bo==fo + dc0 + noHuf + stream len in R10 set {26,27,32,35,39,54,55}.
Report token byte; prefer C0-class.
"""
from o5 import enc, dec, parse_comp
import o5

WANT = {26, 27, 32, 35, 39, 54, 55}
def lcg(seed):
    x = seed
    while True:
        x = (x*1103515245+12345) & 0x7fffffff
        yield x

def sparse(n, k, seed, bg=0x00):
    g = lcg(seed); o = bytearray([bg])*n
    for _ in range(k):
        o[next(g) % n] = (next(g) % 255) + 1
    return bytes(o)
def run_tail(n, r, seed, v=0x41):
    g = lcg(seed)
    return bytes([v])*(n-r) + bytes(next(g) & 0xFF for _ in range(r))
def tail_run(n, r, seed, v=0x41):
    g = lcg(seed)
    return bytes(next(g) & 0xFF for _ in range(r)) + bytes([v])*(n-r)
def two_run(n, j, a=0x41, b=0x42):
    return bytes([a])*j + bytes([b])*(n-j)

hits = []
def consider(raw, tname, sel=0xE05):
    n = len(raw)
    b = enc(sel, raw)
    p = parse_comp(b)
    if 'err' in p: return
    if p['bo'] == p['fo'] and p['dc'] == 0 and p['m'][0] != 2 and len(b) in WANT:
        rc, o = dec(sel, b, n+16)
        ok = (rc == n and o == raw)
        c0 = 'C0' if len(b) > 10 and (b[10] & 0xE0) == 0xC0 else '--'
        print('HIT %s sel=%s n=%d len=%d bo=fo=%d ds=%d modes=%04x tc=%d lc=%d litc=%d b10=%02x[%s] b11=%02x RT=%s' % (
            tname, hex(sel), n, len(b), p['bo'], p['ds'], p['modes'],
            p['tc'], p['lc'], p['litc'], b[10] if len(b) > 10 else -1, c0,
            b[11] if len(b) > 11 else -1, ok), flush=True)
        tag = 'b1c_%s-n%d-%dB' % (tname, n, len(b))
        open('mint_%s.bin' % tag, 'wb').write(b)
        open('mint_%s.raw' % tag, 'wb').write(raw)
        hits.append(tag)

for n in [31, 32, 33, 65, 255, 256, 257, 512, 513]:
    for k in (1, 2, 3, 5, 8):
        for seed in range(12):
            consider(sparse(n, k, 1000+seed), 'sp%d-s%d' % (k, seed))
    consider(sparse(n, 3, 7, 0xFF), 'sp3ff')
    consider(sparse(n, 3, 7, 0x41), 'sp3A')
    for r in (1, 2, 3, 5, 8):
        for seed in range(6):
            consider(run_tail(n, r, 2000+seed), 'rt%d-s%d' % (r, seed))
            consider(tail_run(n, r, 3000+seed), 'tr%d-s%d' % (r, seed))
    for j in (1, 2, 3, 5, 8, 13, 21):
        if j < n: consider(two_run(n, j), 'tw%d' % j)
print('hits=%d decodes=%d encodes=%d' % (len(hits), o5.ORACLE_DECODES, o5.ORACLE_ENCODES))
