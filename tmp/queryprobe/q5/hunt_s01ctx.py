"""hunt_s01ctx.py — find 51B 09-led + L0[6]=one-hot (s01-exact ctx); profile hit.

Encodes free; ~80 decodes for profile.
"""
from o5 import enc, dec, parse_comp, lane_heads
import o5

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
def cyc(n, u, a=1, c=0, base=0):
    return bytes(base + ((i*a+c) % u) for i in range(n))

ONEHOT = {0x01,0x02,0x04,0x08,0x10,0x20,0x40,0x80}
found = []
tried = 0
for n in [79,80,81,82,83,84,85,95,96,97,98,99,100,101,102,63,64,65]:
    for k in (1,2,3,4,5,6,8,10,13):
        for seed in range(15):
            raw = sparse(n, k, 5000+seed)
            b = enc(0xE00, raw); tried += 1
            p = parse_comp(b)
            if 'err' in p or len(b) != 51: continue
            L0 = b[11:21]
            if L0[0] == 0x09 and L0[6] in ONEHOT and L0[1]==0 and L0[2]==0 and L0[3]==0 and L0[5]==0 and L0[7]==0:
                p2 = parse_comp(b)
                if p2.get('modes') == 0x4A and p2.get('dc') == 0 and p2.get('ib') == 4:
                    rc, o = dec(0xE00, b, n+16)
                    print('HIT n=%d k=%d seed=%d L0=%s ds=%d RT=%s' % (n, k, seed, L0.hex(), p2['ds'], rc==n and o==raw), flush=True)
                    open('mint_s01ctx-n%d.bin' % n,'wb').write(b)
                    open('mint_s01ctx-n%d.raw' % n,'wb').write(raw)
                    found.append(n)
    for u in (3,4,5,6,7,8,11,12,13,14):
        for (a,c,base) in [(1,0,0),(7,1,0),(1,0,65),(3,2,0)]:
            raw = cyc(n, u, a, c, base)
            b = enc(0xE00, raw); tried += 1
            p = parse_comp(b)
            if 'err' in p or len(b) != 51: continue
            L0 = b[11:21]
            if L0[0] == 0x09 and L0[6] in ONEHOT and L0[1]==0 and L0[2]==0 and L0[3]==0 and L0[5]==0 and L0[7]==0:
                if p.get('modes') == 0x4A and p.get('dc') == 0 and p.get('ib') == 4:
                    rc, o = dec(0xE00, b, n+16)
                    print('HIT cyc n=%d u=%d a=%d c=%d base=%d L0=%s RT=%s' % (n,u,a,c,base,L0.hex(),rc==n and o==raw), flush=True)
                    open('mint_s01ctx-cyc-n%d-u%d.bin' % (n,u),'wb').write(b)
                    open('mint_s01ctx-cyc-n%d-u%d.raw' % (n,u),'wb').write(raw)
                    found.append(('cyc',n,u))
print('tried=%d found=%s decodes=%d' % (tried, found, o5.ORACLE_DECODES))
