"""decode28.py — own fresh COMP/lit-HUF lane dissector for Q28.

From Q27-log S1 desc + SPECFINAL-v4 S3.3/S3.5/S3.7/S3.8 (never port/
evidence/main-LZMESH). Framing/footer via oq.parse_comp (black box)
+ own shape checks. Per lane: L, C, k=8L-C, lastL, P.
"""
import sys
sys.path.insert(0, '..')
import oq

BTAB = {(7, 6): 32, (7, 7): 96, (9, 4): 8, (9, 5): 8, (9, 6): 8, (9, 7): 72}
# (10,k) SPEC-UNTOUCHED candidates (no hunter leg either way yet):
CAND10 = {(10, 4): 8, (10, 5): 8, (10, 6): 40, (10, 7): 40}


class ScopeExclude(Exception):
    pass


class ShapeFail(Exception):
    pass


def u16(b, o):
    return b[o] | (b[o + 1] << 8)


def u32(b, o):
    return b[o] | (b[o + 1] << 8) | (b[o + 2] << 16) | (b[o + 3] << 24)


def popcount(x):
    return bin(x).count('1')


def canon_rev(lengths, maxlen):
    """Canonical ascending codes, bit-reversed LSB-first.
    Returns (revmap, maxl): revmap[L] = {revcode: sym}."""
    syms = sorted([s for s, L in enumerate(lengths) if L > 0],
                  key=lambda s: (lengths[s], s))
    revmap = {}
    code = 0
    prevL = 0
    maxl = 0
    for s in syms:
        L = lengths[s]
        if L > maxlen:
            raise ShapeFail('len %d > maxlen %d' % (L, maxlen))
        code <<= (L - prevL)
        prevL = L
        maxl = max(maxl, L)
        rev = 0
        for i in range(L):
            rev |= ((code >> i) & 1) << (L - 1 - i)
        revmap.setdefault(L, {})[rev] = s
        code += 1
    return revmap, maxl


class LaneBits:
    __slots__ = ('buf', 'pos', 'nbits', 'lastL')

    def __init__(self, buf):
        self.buf = buf
        self.pos = 0
        self.nbits = len(buf) * 8
        self.lastL = 0

    def get(self, n):
        v = 0
        for i in range(n):
            p = self.pos
            if p >= self.nbits:
                raise ShapeFail('lane overread')
            v |= ((self.buf[p >> 3] >> (p & 7)) & 1) << i
            self.pos += 1
        return v

    def match(self, revmap, maxl):
        v = 0
        for L in range(1, maxl + 1):
            p = self.pos
            if p >= self.nbits:
                raise ShapeFail('lane overread in match')
            v |= ((self.buf[p >> 3] >> (p & 7)) & 1) << (L - 1)
            self.pos += 1
            d = revmap.get(L)
            if d is not None and v in d:
                self.lastL = L
                return d[v]
        raise ShapeFail('no code match')


def invert_index(idx_bytes, ib):
    fields = []
    for i in range(7):
        v = 0
        for j in range(ib):
            p = i * ib + j
            v |= ((idx_bytes[p >> 3] >> (p & 7)) & 1) << j
        fields.append(v)
    return fields


def dissect(blob, n):
    """Dissect single-COMP-block blob. Returns cell dict or raises
    ScopeExclude / ShapeFail."""
    if len(blob) < 10 or blob[0] != 0x01:
        raise ScopeExclude('not-single-comp')
    d = oq.parse_comp(blob)
    if not isinstance(d, dict):
        raise ScopeExclude('parse-err')
    ds, bo, fo = d['ds'], d['bo'], d['fo']
    tc, lc, litc, dc = d['tc'], d['lc'], d['litc'], d['dc']
    m1, m2, m3, m4 = d['m1'], d['m2'], d['m3'], d['m4']
    # own shape checks
    if not (len(blob) == fo + 11 and blob[fo + 10] == 0xFF):
        raise ScopeExclude('not-single-block')
    if not (bo >= 9 and bo <= fo and fo < ds):
        raise ShapeFail('framing gates')
    if ds != n:
        raise ScopeExclude('ds-mismatch')
    if dc != 0:
        raise ScopeExclude('scope-dist')
    if not (m1 == 2 and m2 in (0, 1) and m3 in (0, 1) and m4 == 0):
        nhuf = sum(1 for m in (m1, m2, m3, m4) if m == 2)
        if nhuf > 1:
            raise ScopeExclude('scope-multi')
        raise ScopeExclude('scope-nohuf')
    aux = blob[9:bo]
    nff = aux.count(255)
    # lane region
    region = blob[bo:fo]
    ib = region[-1] >> 3
    if not (1 <= ib <= 23):
        raise ShapeFail('ib range')
    idx_size = max(4, (7 * ib + 12) >> 3)
    if not (len(region) > idx_size):
        raise ShapeFail('region<=index')
    if ib != d.get('ib') or idx_size != d.get('idx_size'):
        raise ShapeFail('ib/idx mismatch vs oq')
    payload = len(region) - idx_size
    idx = region[payload:payload + idx_size]
    lens = invert_index(idx, ib)
    L7 = payload - sum(lens)
    if L7 < 0:
        raise ShapeFail('lane7 negative')
    lens.append(L7)
    # starts<=payload
    s = 0
    for L in lens:
        s += L
        if s > payload:
            raise ShapeFail('starts>payload')
    lanes = []
    off = 0
    for L in lens:
        lanes.append(LaneBits(region[off:off + L]))
        off += L
    # lane0 header: 11x3b meta + 32b bitmap
    meta = [lanes[0].get(3) for _ in range(11)]
    for v in meta:
        if v > 7:
            raise ShapeFail('meta>7')
    bitmap = lanes[0].get(32)
    if bitmap == 0:
        raise ShapeFail('bitmap zero')
    pop = popcount(bitmap)
    used = 8 * pop
    # meta table (Kraft 32); degenerate single -> two 1-bit codes
    nz = [i for i, L in enumerate(meta) if L > 0]
    if len(nz) == 1:
        mrev = {1: {0: nz[0], 1: nz[0]}}
        mmax = 1
    else:
        if sum(1 << (5 - L) for L in meta if L > 0) != 32:
            raise ShapeFail('meta Kraft')
        mrev, mmax = canon_rev(meta, 5)
    # used lengths round-robin i%8
    lengths = [0] * 256
    lensyms = [lanes[j % 8].match(mrev, mmax) for j in range(used)]
    it = iter(lensyms)
    for g in range(32):
        if (bitmap >> g) & 1:
            for t in range(8):
                lengths[8 * g + t] = next(it)
    if sum(1 << (10 - L) for L in lengths if L > 0) != 1024:
        raise ShapeFail('main Kraft')
    lrev, lmax = canon_rev(lengths, 10)
    # litc symbols round-robin (used%8==0 so restart==continue)
    for t in range(litc):
        lanes[t % 8].match(lrev, lmax)
    # per-lane pads
    out = []
    for i, ln in enumerate(lanes):
        L = lens[i]
        C = ln.pos
        k = 8 * L - C
        if k < 0:
            raise ShapeFail('k<0 lane%d' % i)
        P = 0
        for j in range(k):
            p = C + j
            P |= ((ln.buf[p >> 3] >> (p & 7)) & 1) << j
        out.append({'L': L, 'C': C, 'k': k, 'lastL': ln.lastL, 'P': P})
    return {'tc': tc, 'lc': lc, 'litc': litc, 'dc': dc, 'm1': m1,
            'm2': m2, 'm3': m3, 'm4': m4, 'nff': nff, 'bo': bo,
            'fo': fo, 'ib': ib, 'lanes': out, 'kmax': max(o['k'] for o in out)}


def emit_verdict(cell):
    """Row-(a) check on emit path. Returns list of (lane,key,P,expect,ok)."""
    rows = []
    for i, o in enumerate(cell['lanes']):
        key = (o['lastL'], o['k'])
        exp = BTAB.get(key, 0)
        rows.append((i, key, o['P'], exp, o['P'] == exp))
    return rows


def selftest():
    # T1: S3.3 dissection ib5
    f = invert_index(bytes([0x39, 0xca, 0x18, 0x5f, 0x2c]), 5)
    assert f == [25, 17, 18, 17, 17, 15, 17], f
    # T2: h_skew250 lane0 header
    ln = LaneBits(bytes([0x09, 0x00, 0x00, 0x00, 0x00, 0x02, 0x00, 0x00,
                          0x0c]))
    meta = [ln.get(3) for _ in range(11)]
    assert meta == [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0], meta
    assert ln.get(32) == 0x100, hex(ln.pos)
    # T3: codec roundtrip (synthetic)
    import random
    rng = random.Random(7)
    lengths = [0] * 256
    for s in range(200):
        lengths[s] = rng.choice([5, 6, 7, 8, 9])
    # force Kraft: use equal-length subset instead
    lengths = [8] * 256
    assert sum(1 << (10 - L) for L in lengths if L > 0) == 1024
    rev, mx = canon_rev(lengths, 10)
    fwd = {}
    for L, d in rev.items():
        for rc, s in d.items():
            fwd[s] = (rc, L)
    bits = []
    seq = [rng.randrange(256) for _ in range(300)]
    for s in seq:
        rc, L = fwd[s]
        for i in range(L):
            bits.append((rc >> i) & 1)
    nbytes = (len(bits) + 7) // 8
    buf = bytearray(nbytes)
    for i, b in enumerate(bits):
        buf[i >> 3] |= b << (i & 7)
    rd = LaneBits(bytes(buf))
    got = [rd.match(rev, mx) for _ in range(300)]
    assert got == seq
    print('SELFTEST T1/T2/T3 PASS')


if __name__ == '__main__':
    selftest()
