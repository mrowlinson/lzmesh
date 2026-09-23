#!/usr/bin/env python3
"""u11lib — U11CLOSER own reimplementation. No Apple contact in this file.
Hash model from Q1FINDER5.md §0 formulas. Builders own. Walk per S2.8."""
import hashlib, math, struct, sys

C1 = 0x995D97CB4C1DB100
C2 = 0x97CB4C1DB1000000
C3 = 0x3779B100
M64 = (1 << 64) - 1
CAPS = {0: 18, 1: 18, 5: 18, 9: 21}   # S5.7d: L1/L5 clamp 18, L9 clamp 21 (L0: no finder; 18 placeholder)

def hb(n, level):
    return min(CAPS[level], math.floor(math.log2(n + 1)) + 5)

def h1(w, b):
    return ((w * C1) & M64) >> (64 - b)

def h2(w, b):
    return ((w * C2) & M64) >> (64 - b)

def h3(w32):
    return ((w32 * C3) & 0xFFFFFFFF) >> 20

def w64_at(buf, p):
    return struct.unpack_from('<Q', buf, p)[0]

def w32_at(buf, p):
    return struct.unpack_from('<I', buf, p)[0]

# --- filler: xorshift64* (own standard impl) ---
def xs64s(seed, n):
    a = seed & M64 or 1
    out = bytearray()
    while len(out) < n:
        a ^= (a >> 12) & M64; a &= M64
        a ^= (a << 25) & M64; a &= M64
        a ^= (a >> 27) & M64; a &= M64
        out += struct.pack('<Q', (a * 0x2545F4914F6CDD1D) & M64)
    return bytes(out[:n])

def textlike(seed, n):
    raw = xs64s(seed, n)
    alpha = b'abcdefghijklmnopqrstuvwxyz       .,;:-\n'
    return bytes(alpha[b % len(alpha)] for b in raw)

def alpha_n(seed, n, k):
    raw = xs64s(seed, n)
    return bytes(b % k for b in raw)

# --- island cell: filler + island (copy of filler[P-d:P-d+L] at P) + unique guards ---
def island_cell(n, d, L, P, seed=7, fill=b'xs'):
    if fill == b'xs':
        buf = bytearray(xs64s(seed, n))
    elif fill == b'z':
        buf = bytearray(n)
    elif fill == b'p4':
        buf = bytearray((i % 4 for i in range(n)))
    else:
        raise ValueError('fill')
    assert 0 < d <= P and P + L <= n
    # unique 8B guards around island (probabilistically unique in xs filler)
    g1 = xs64s(seed ^ 0x9E37, 8); g2 = xs64s(seed ^ 0x51F7, 8)
    buf[P:P + L] = buf[P - d:P - d + L]
    if P - 8 >= 0:
        buf[P - 8:P] = g1
    if P + L + 8 <= n:
        buf[P + L:P + L + 8] = g2
    return bytes(buf)

def eight_repeats(buf):
    """map 8B-word -> list of positions (for uniqueness audit)."""
    seen = {}
    for p in range(len(buf) - 7):
        w = buf[p:p + 8]
        seen.setdefault(w, []).append(p)
    return {w: ps for w, ps in seen.items() if len(ps) > 1}

# --- stride model: step=1+(lits>>8); visits from 1 while no-match (lits+=1/visit) ---
def stride_visits(lits0=0, vmax=3000):
    v, lits, out = 1, lits0, []
    while v <= vmax:
        out.append(v)
        lits += 1
        v += 1 + (lits >> 8)
    return out

def first_gap(lits0=0, vmax=3000):
    vs = stride_visits(lits0, vmax)
    for a, b in zip(vs, vs[1:]):
        if b - a > 1:
            return (a, b)
    return None

# --- S2.8 walk ---
def walk(enc):
    pos, sizes, tags = 0, [], []
    n = len(enc)
    while True:
        if pos >= n:
            return {'ok': False, 'why': 'ran-out'}
        t = enc[pos]
        tags.append(t)
        if t == 0xFF:
            return {'ok': pos == n - 1, 'sizes': sizes, 'tags': tags,
                    'trailing': n - 1 - pos, 'why': '' if pos == n - 1 else 'trailing'}
        elif t == 0x00:
            if pos + 5 > n:
                return {'ok': False, 'why': 'raw-hdr'}
            ds = struct.unpack_from('<I', enc, pos + 1)[0]
            sizes.append(ds)
            pos += 5 + ds
        elif t == 0x01:
            if pos + 9 > n:
                return {'ok': False, 'why': 'comp-hdr'}
            fo = struct.unpack_from('<H', enc, pos + 7)[0]
            ds = struct.unpack_from('<I', enc, pos + 1)[0]
            sizes.append(ds)
            pos += fo + 10
        else:
            return {'ok': False, 'why': 'badtag@%d' % pos}

def sha(b):
    return hashlib.sha256(b).hexdigest()

if __name__ == '__main__':
    print('C1=%016x C2=%016x C3=%08x' % (C1, C2, C3))
    for lv in (5, 9):
        print('L%d hb:' % lv, [(N, hb(N, lv)) for N in (100, 2000, 8190, 8191, 16382, 16383, 32766, 32767, 65534, 65535, 65536)])
    print('gap lits0=0:', first_gap(0), 'lits0=1:', first_gap(1))
    # fresh words for H1
    import random
    r = random.Random(0x11)
    words = [r.getrandbits(64) for _ in range(24)]
    for w in words:
        print('W %016x h1b15=%d h2b15=%d' % (w, h1(w, 15), h2(w, 15)))
