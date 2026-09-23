"""mint_q1.py — mint oracle-native 51/59/75B Q1-family shapes (e00) + B1 runs.

Wall: oracle ENC only + parse. Saves hits as q5 .bin (own minted bytes).
"""
import o5
from o5 import enc, dec, parse_comp

def tex_cyc0(u, n): return bytes(i % u for i in range(n))
def tex_cycA(u, n): return bytes(65 + (i % u) for i in range(n))
def tex_cyc7(u, n): return bytes((i*7+1) % u for i in range(n))
def tex_lcg(u, n, seed=1):
    x = seed; o = bytearray()
    for _ in range(n):
        x = (x*1103515245+12345) & 0x7fffffff
        o.append(x % u)
    return bytes(o)
def tex_alpha(n, u=26): return bytes(65+(i % u) for i in range(n))
def tex_period(n, p, u=4):
    pat = bytes((i*5+1) % u for i in range(p))
    return bytes(pat[i % p] for i in range(n))
def tex_sparse(n, k=8):
    o = bytearray(n)
    for i in range(0, n, k): o[i] = (i % 251) + 1
    return bytes(o)
def tex_run(n, v=0x41): return bytes([v])*n

TEXS = {'cyc0': tex_cyc0, 'cycA': tex_cycA, 'cyc7': tex_cyc7,
        'lcg1': lambda u, n: tex_lcg(u, n, 1)}
HITS = []
# Q4a first-HUF (u,n): (2,42)(3,50)(4,50)(5,58)(6,58)(7,59)(8,66)(10,73)(11,74)(14,82)(26,107)
QN = [(2,42),(3,50),(4,50),(5,58),(6,58),(7,59),(8,66),(10,73),(11,74),(14,82),(26,107)]
ns_extra = [63,64,65,100,127,128,129,255,256,257]
tried = 0
for name, fn in TEXS.items():
    for (u, n0) in QN:
        for n in range(n0-3, n0+4):
            if n < 8: continue
            raw = fn(u, n)
            b = enc(0xE00, raw)
            tried += 1
            p = parse_comp(b)
            if 'err' in p: continue
            if p['len'] in (51,59,75) and p['modes'] == 0x4A and p['dc'] == 0 and p['ib'] == 4:
                rc, o = dec(0xE00, b, n+16)
                ok = (rc == n and o == raw)
                HITS.append((name, u, n, p, ok))
                print('HIT', name, 'u=%d' % u, 'n=%d' % n, p, 'RT=', ok, flush=True)
    for n in ns_extra:
        for u in (3,4,5,6,8,11,12):
            raw = fn(u, n)
            b = enc(0xE00, raw)
            tried += 1
            p = parse_comp(b)
            if 'err' in p: continue
            if p['len'] in (51,59,75) and p['modes'] == 0x4A and p['dc'] == 0 and p['ib'] == 4:
                rc, o = dec(0xE00, b, n+16)
                ok = (rc == n and o == raw)
                HITS.append((name, u, n, p, ok))
                print('HIT', name, 'u=%d' % u, 'n=%d' % n, p, 'RT=', ok, flush=True)
# other textures
for name, fn in [('alpha26', lambda u,n: tex_alpha(n)), ('period4', lambda u,n: tex_period(n,4)),
                 ('period16', lambda u,n: tex_period(n,16)), ('sparse8', lambda u,n: tex_sparse(n,8)),
                 ('sparse13', lambda u,n: tex_sparse(n,13))]:
    for n in list(range(40, 135)) + [255,256,257]:
        raw = fn(0, n)
        b = enc(0xE00, raw)
        tried += 1
        p = parse_comp(b)
        if 'err' in p: continue
        if p['len'] in (51,59,75) and p['modes'] == 0x4A and p['dc'] == 0 and p['ib'] == 4:
            rc, o = dec(0xE00, b, n+16)
            ok = (rc == n and o == raw)
            HITS.append((name, 0, n, p, ok))
            print('HIT', name, 'n=%d' % n, p, 'RT=', ok, flush=True)
print('tried=', tried, 'hits=', len(HITS), 'decodes=', o5.ORACLE_DECODES, 'encodes=', o5.ORACLE_ENCODES)
# save hits
import pickle
saved = []
for (name, u, n, p, ok) in HITS:
    fn = TEXS.get(name, None)
    raw = fn(u, n) if fn else {'alpha26': tex_alpha}.get(name, lambda u,n: tex_alpha(n))(u, n) if False else None
    # regenerate raw by name
    if name in TEXS: raw = TEXS[name](u, n)
    elif name == 'alpha26': raw = tex_alpha(n)
    elif name == 'period4': raw = tex_period(n,4)
    elif name == 'period16': raw = tex_period(n,16)
    elif name == 'sparse8': raw = tex_sparse(n,8)
    elif name == 'sparse13': raw = tex_sparse(n,13)
    b = enc(0xE00, raw)
    tag = '%s-u%d-n%d-%dB' % (name, u, n, len(b))
    open('mint_%s.bin' % tag, 'wb').write(b)
    open('mint_%s.raw' % tag, 'wb').write(raw)
    saved.append(tag)
print('saved:', saved)
