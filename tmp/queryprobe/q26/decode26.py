"""Q26 fresh TRUE-parse decoder (own implementation from Q25-log S1 desc + SPECFINAL S3).

Single-COMP-block, dc==0, lit-HUF-only cells -> per-lane (lastL,k,P).
No port contact. Black-box oq use only (encode/decode/parse_comp).
"""
import sys
sys.path.insert(0, '..')
import oq


def rd(bits_src, pos, n):
    v = 0
    for i in range(n):
        p = pos + i
        v |= ((bits_src[p >> 3] >> (p & 7)) & 1) << i
    return v


def canon(lengths, maxlen):
    """lengths[sym]=bitlen or 0. -> {length: {revval: sym}} LSB-first match tables."""
    tabs = {}
    code = 0
    for ln in range(1, maxlen + 1):
        d = {}
        for s, l in enumerate(lengths):
            if l == ln:
                r = 0
                for i in range(ln):
                    r |= ((code >> i) & 1) << (ln - 1 - i)
                d[r] = s
                code += 1
        if d:
            tabs[ln] = d
        code <<= 1
    return tabs


def kraft(lengths, maxlen):
    return sum((1 << (maxlen - l)) for l in lengths if l > 0)


class Lane:
    def __init__(self, data):
        self.d = data
        self.pos = 0
        self.last_code_len = None   # bit-length of last Huffman code read
        self.last_val = None        # value of last code read
        self.last_sym_len = None    # bit-length of last MAIN-symbol code
        self.ncodes = 0

    def read(self, n):
        v = rd(self.d, self.pos, n)
        self.pos += n
        return v

    def dec(self, tabs, maxlen, issym=False):
        v = 0
        for ln in range(1, maxlen + 1):
            v |= ((self.d[self.pos >> 3] >> (self.pos & 7)) & 1) << (ln - 1)
            self.pos += 1
            d = tabs.get(ln)
            if d is not None and v in d:
                self.last_code_len = ln
                self.last_val = d[v]
                self.ncodes += 1
                if issym:
                    self.last_sym_len = ln
                return d[v]
        raise ValueError('no match')


def parse(blob):
    """Return cell dict or {'err':...}. Single COMP + END only."""
    if not blob or blob[0] != 0x01:
        return {'err': 'tag'}
    ds = int.from_bytes(blob[1:5], 'little')
    bo = int.from_bytes(blob[5:7], 'little')
    fo = int.from_bytes(blob[7:9], 'little')
    if len(blob) != fo + 11:
        return {'err': 'len'}
    if blob[fo + 10] != 0xFF:
        return {'err': 'end'}
    modes = int.from_bytes(blob[fo:fo + 2], 'little')
    tc = int.from_bytes(blob[fo + 2:fo + 4], 'little')
    lc = int.from_bytes(blob[fo + 4:fo + 6], 'little')
    litc = int.from_bytes(blob[fo + 6:fo + 8], 'little')
    dc = int.from_bytes(blob[fo + 8:fo + 10], 'little')
    m = [(modes >> (3 * i)) & 7 for i in range(4)]
    aux = bytes(blob[9:bo])
    region = bytes(blob[bo:fo])
    ib = region[-1] >> 3
    if not (1 <= ib <= 23):
        return {'err': 'ib'}
    idx_size = max(4, (7 * ib + 12) >> 3)
    payload = region[:len(region) - idx_size]
    idx = region[len(region) - idx_size:]
    lens = [rd(idx, j * ib, ib) for j in range(7)]
    l7 = len(payload) - sum(lens)
    if l7 < 0:
        return {'err': 'l7'}
    lens.append(l7)
    lanes = []
    o = 0
    for L in lens:
        lanes.append(Lane(payload[o:o + L]))
        o += L
    return {'ds': ds, 'bo': bo, 'fo': fo, 'modes': modes, 'tc': tc, 'lc': lc,
            'litc': litc, 'dc': dc, 'm': m, 'aux': aux,
            'nff': aux.count(0xFF), 'ib': ib, 'lens': lens, 'lanes': lanes}


def trueparse(blob):
    """Full TRUE-parse of dc==0 lit-HUF-only cell. Returns cell+lanekeys or err."""
    c = parse(blob)
    if 'err' in c:
        return c
    if not (c['dc'] == 0 and c['m'][0] == 2 and c['m'][1] != 2 and c['m'][2] != 2):
        return {'err': 'not-single-huf', 'm': c['m'], 'dc': c['dc']}
    L = c['lanes']
    try:
        meta = [L[0].read(3) for _ in range(11)]
        if max(meta) > 7:
            return {'err': 'meta7'}
        mk = kraft(meta, 5)
        if mk != 32:
            return {'err': 'mkraft', 'mk': mk}
        mtabs = canon(meta, 5)
        bm = L[0].read(32)
        if bm == 0:
            return {'err': 'bitmap0'}
        pop = bin(bm).count('1')
        used = 8 * pop
        vals = []
        for j in range(used):
            vals.append(L[j % 8].dec(mtabs, 5))
        main = [0] * 256
        vi = 0
        for g in range(32):
            if (bm >> g) & 1:
                for t in range(8):
                    main[8 * g + t] = vals[vi]
                    vi += 1
        assert vi == used
        hk = kraft(main, 10)
        if hk != 1024:
            return {'err': 'hkraft', 'hk': hk}
        htabs = canon(main, 10)
        syms = []
        for i in range(c['litc']):
            syms.append(L[i % 8].dec(htabs, 10, issym=True))
    except (ValueError, IndexError) as e:
        return {'err': 'decfail', 'what': str(e)}
    out = []
    for j, ln in enumerate(L):
        Lb = c['lens'][j]
        C = ln.pos
        k = 8 * Lb - C
        out.append({'lane': j, 'L': Lb, 'C': C, 'k': k,
                    'kcheck': (-C) & 7,
                    'lastL': ln.last_code_len, 'lastV': ln.last_val,
                    'lastSym': ln.last_sym_len,
                    'P': rd(ln.d, C, k) if k > 0 else 0,
                    'ncodes': ln.ncodes})
    c['lanekeys'] = out
    c['meta'] = meta
    c['bitmap'] = bm
    c['mainlen'] = main
    return c
