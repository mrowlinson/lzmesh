# decode27.py — fresh DEF-2 lane-measurement decoder, Q27 round.
# Own code from Q26-log S1 desc + SPECFINAL-v3 S3.3/S3.5/S3.7/S3.8.
# Oracle oq used ONLY as black box (encode/decode/parse_comp); no port/evidence contact.
import sys as _sys
_sys.path.insert(0, '..')
import oq  # noqa: E402  (docstring+signatures use only; source never read)

B_TAB = {(7, 6): 32, (7, 7): 96, (9, 4): 8, (9, 5): 8, (9, 6): 8, (9, 7): 72}


class CellError(Exception):
    pass


def index_fields(region, ib):
    index_size = max(4, (7 * ib + 12) >> 3)
    if len(region) <= index_size:
        raise CellError('region<=index')
    payload_len = len(region) - index_size
    idx = region[payload_len:]
    bits = []
    for b in idx:
        for i in range(8):
            bits.append((b >> i) & 1)
    lens = []
    pos = 0
    for _ in range(7):
        v = 0
        for i in range(ib):
            v |= bits[pos + i] << i
        pos += ib
        lens.append(v)
    return lens, payload_len, index_size


def canon_table(lengths, maxlen):
    tab = {}
    code = 0
    for ln in range(1, maxlen + 1):
        for s in sorted(i for i, L in enumerate(lengths) if L == ln):
            r = 0
            for i in range(ln):
                r |= ((code >> i) & 1) << (ln - 1 - i)
            if (ln, r) in tab:
                raise CellError('dup-code')
            tab[(ln, r)] = s
            code += 1
        code <<= 1
    return tab


def kraft(lengths, maxlen):
    return sum(1 << (maxlen - ln) for ln in lengths if ln > 0)


class BitReader(object):
    def __init__(self, data):
        self.d = data
        self.p = 0
        self.n = len(data) * 8

    def get(self):
        if self.p >= self.n:
            raise CellError('overread')
        v = (self.d[self.p >> 3] >> (self.p & 7)) & 1
        self.p += 1
        return v

    def getv(self, n):
        v = 0
        for i in range(n):
            v |= self.get() << i
        return v

    def dec(self, tab, maxlen):
        v = 0
        for ln in range(1, maxlen + 1):
            v |= self.get() << (ln - 1)
            if (ln, v) in tab:
                return tab[(ln, v)], ln
        raise CellError('no-match')


def measure(blob):
    """Measure DEF-2 per-lane (L,C,k,lastL,P) + (tc,nff). Scope: single-COMP,
    dc0, lit-HUFFMAN-only (m1==2, m2/m3 in {0,1}, m4==0). Raises CellError."""
    if not blob or blob[0] != 0x01:
        raise CellError('tag')
    pc = oq.parse_comp(blob)  # black-box framing/footer
    ds, bo, fo = pc['ds'], pc['bo'], pc['fo']
    tc, litc, dc = pc['tc'], pc['litc'], pc['dc']
    m1, m2, m3, m4 = pc['m1'], pc['m2'], pc['m3'], pc['m4']
    blklen = fo + 10
    if len(blob) != blklen + 1 or blob[blklen] != 0xFF:
        raise CellError('shape')
    if blob[1:5] != ds.to_bytes(4, 'little'):
        raise CellError('ds')
    if dc != 0 or m4 != 0:
        raise CellError('scope-dist')
    if m1 != 2:
        raise CellError('scope-lit')
    if m2 == 2 or m3 == 2:
        raise CellError('scope-multi')
    region = blob[bo:fo]
    if len(region) == 0:
        raise CellError('empty-region')
    ib = region[-1] >> 3
    if not (1 <= ib <= 23):
        raise CellError('ib')
    lens7, payload_len, _isz = index_fields(region, ib)
    if sum(lens7) > payload_len:
        raise CellError('starts')
    lane_len = lens7 + [payload_len - sum(lens7)]
    lanes = []
    off = 0
    for L in lane_len:
        lanes.append(region[off:off + L])
        off += L
    rd = [BitReader(x) for x in lanes]
    meta = [rd[0].getv(3) for _ in range(11)]
    bitmap = rd[0].getv(32)
    if bitmap == 0:
        raise CellError('bitmap0')
    if kraft(meta, 5) != 32:
        # degenerate single-value meta -> two 1-bit codes
        nz = [i for i, m in enumerate(meta) if m > 0]
        if len(nz) == 1 and meta[nz[0]] == 1:
            mtab = {(1, 0): nz[0], (1, 1): nz[0]}
        else:
            raise CellError('meta-kraft')
    else:
        mtab = canon_table(meta, 5)
    pop = bin(bitmap).count('1')
    used = 8 * pop
    lengths = [0] * 256
    vals = []
    lastL = [None] * 8
    for j in range(used):
        ln = j % 8
        s, ln2 = rd[ln].dec(mtab, 5)
        vals.append(s)
        lastL[ln] = ln2
    setbits = [g for g in range(32) if (bitmap >> g) & 1]
    for gi, g in enumerate(setbits):
        for t in range(8):
            lengths[8 * g + t] = vals[8 * gi + t]
    if any(ln > 10 for ln in lengths):
        raise CellError('len-range')
    if kraft(lengths, 10) != 1024:
        raise CellError('main-kraft')
    stab = canon_table(lengths, 10)
    for j in range(litc):
        ln = j % 8
        _s, ln2 = rd[ln].dec(stab, 10)
        lastL[ln] = ln2
    out = []
    for i in range(8):
        C = rd[i].p
        L = len(lanes[i])
        k = 8 * L - C
        if not (0 <= k <= 7):
            raise CellError('k-gate')
        if lastL[i] is None:
            raise CellError('nolast')
        P = 0
        for t in range(k):
            pos = C + t
            P |= ((lanes[i][pos >> 3] >> (pos & 7)) & 1) << t
        out.append({'L': L, 'C': C, 'k': k, 'lastL': lastL[i], 'P': P})
    aux = blob[9:bo]
    return {'ds': ds, 'bo': bo, 'fo': fo, 'tc': tc, 'litc': litc, 'dc': dc,
            'm1': m1, 'm2': m2, 'm3': m3, 'm4': m4, 'nff': aux.count(0xFF),
            'lanes': out}


def _selftest():
    # T1: S3.3 dissection c_code200k ib5
    idx = bytes([0x39, 0xca, 0x18, 0x5f, 0x2c])
    region = bytes(144) + idx
    lens7, plen, isz = index_fields(region, 5)
    assert lens7 == [25, 17, 18, 17, 17, 15, 17], lens7
    assert plen == 144 and isz == 5 and plen - sum(lens7) == 18
    # T2: S3.8 h_skew250 lane0 header
    l0 = bytes([0x09, 0x00, 0x00, 0x00, 0x00, 0x02, 0x00, 0x00, 0x0c])
    r = BitReader(l0)
    meta = [r.getv(3) for _ in range(11)]
    assert meta[0] == 1 and meta[1] == 1 and all(m == 0 for m in meta[2:]), meta
    assert r.getv(32) == 0x100
    assert r.p == 65
    # T3: canonical codec roundtrip incl Kraft (deterministic Kraft-1024 multisets)
    import random
    rng = random.Random(27)
    multis = []
    multis.append([8] * 256)  # flat: 256 x 2^2 = 1024
    # skewed: split some 8s into pairs (7->8,8 etc. keep Kraft): replace one
    # len-L by two len-(L+1) preserves Kraft; start flat-8, split 40 times
    for _trial in range(8):
        ms = [8] * 256
        for _split in range(40):
            i = rng.randrange(len(ms))
            if ms[i] < 10:
                ms[i] += 1
                ms.append(ms[i])
        # pad/truncate to 256 symbols keeping Kraft: rebuild deterministically
        # instead use prefix + fix tail: simplest valid skewed family below
        multis.append(None)
    # deterministic skewed family: k pairs at depth 9 + rest at 8 minus k at 8
    # Kraft: (256-2k)*4 + 2k*2 = 1024 - 8k + 4k = 1024 - 4k -> need +4k: add k
    # symbols at depth 7 (each 8 units) and drop k at 8 (each 4): net +4k. exact.
    for k in (1, 5, 20):
        ms = [8] * (256 - 3 * k) + [7] * k + [9] * (2 * k)
        assert len(ms) == 256 and kraft(ms, 10) == 1024
        multis.append(ms)
    multis = [m for m in multis if m is not None]
    for ln in multis:
        tab = canon_table(ln, 10)
        # encode random symbols MSB canonical then bit-reverse, decode back
        inv = {}
        code = 0
        for L in range(1, 11):
            for s in sorted(i for i, x in enumerate(ln) if x == L):
                inv[s] = (code, L)
                code += 1
            code <<= 1
        syms = [s for s, x in enumerate(ln) if x > 0]
        stream = []
        expect = []
        for _ in range(60):
            s = rng.choice(syms)
            expect.append(s)
            c, L = inv[s]
            for i in range(L):
                # LSB-first wire = reversed canonical: c's MSB goes first
                stream.append((c >> (L - 1 - i)) & 1)
        data = bytearray((len(stream) + 7) // 8)
        for i, b in enumerate(stream):
            data[i >> 3] |= b << (i & 7)
        rr = BitReader(bytes(data))
        for s in expect:
            got, _L = rr.dec(tab, 10)
            assert got == s
    print('selftest T1/T2/T3 PASS')


if __name__ == '__main__':
    _selftest()
