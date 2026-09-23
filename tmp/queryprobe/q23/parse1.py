#!/usr/bin/env python3
"""Q23 single-HUF TRUE table-bit parse (lit-only m=2100/m=2000, dc=0).
Method per Q22-apply R-* + SPECFINAL S3.3/S3.5/S3.8:
index invert -> lane payloads -> lane0 11x3b meta + 32b bitmap ->
meta Kraft -> used=8*popcount lengths round-robin -> scatter ascending ->
main Kraft -> litc symbols round-robin (continuous index).
Tracks per lane: C (bits), lastL (last code length, meta then main overwrite),
k=8L-C, m=C mod 8, P (pad field), listed=(lastL,k) in B-TAB.
Black-box: oq encode/decode/parse_comp only. No port contact.
"""
import sys, json
from collections import Counter
sys.path.insert(0, '..')
import oq

BTAB = {(7, 6): 32, (7, 7): 96, (9, 4): 8, (9, 5): 8, (9, 6): 8, (9, 7): 72,
        (10, 4): 8, (10, 5): 8, (10, 6): 40, (10, 7): 40}

def revbits(v, L):
    r = 0
    for i in range(L):
        r = (r << 1) | ((v >> i) & 1)
    return r

def canon_revmap(lengths, maxlen):
    # lengths[sym] = codelen or 0; canonical ascending MSB, stored bit-reversed.
    # returns (revmap[L][revcode]=sym, kraft_target_hit)
    cnt = Counter(l for l in lengths if l > 0)
    code = 0
    revmap = {}
    for L in range(1, maxlen + 1):
        d = {}
        for sym in sorted(s for s, l in enumerate(lengths) if l == L):
            d[revbits(code, L)] = sym
            code += 1
        if d:
            revmap[L] = d
        code <<= 1
    return revmap

def kraft(lengths, maxlen):
    return sum(1 << (maxlen - l) for l in lengths if l > 0)

class Lane:
    __slots__ = ('d', 'p')
    def __init__(self, data):
        self.d = data
        self.p = 0
    def read(self, n):
        v = 0
        d = self.d
        p = self.p
        for i in range(n):
            v |= ((d[p >> 3] >> (p & 7)) & 1) << i
            p += 1
        self.p = p
        return v
    def peek(self, n):
        v = 0
        d = self.d
        p = self.p
        for i in range(n):
            v |= ((d[p >> 3] >> (p & 7)) & 1) << i
            p += 1
        return v

def invert(region):
    ib = region[-1] >> 3
    assert 1 <= ib <= 23, ib
    isize = max(4, (7 * ib + 12) >> 3)
    payload = region[:len(region) - isize]
    idx = region[len(region) - isize:]
    bits = ''.join(format(b, '08b')[::-1] for b in idx)
    lens = []
    for i in range(7):
        f = bits[i * ib:(i + 1) * ib]
        lens.append(int(f[::-1], 2) if f.strip('0') else 0)
    lens.append(len(payload) - sum(lens))
    assert lens[7] >= 0, lens
    assert sum(lens) == len(payload)
    lanes, s = [], 0
    for L in lens:
        lanes.append(payload[s:s + L])
        s += L
    return ib, lanes, isize

def decode_stream(lanes, canon, maxlen, count, start_idx, C, lastL):
    # V3: wire yields canonical bits MSB-first; accumulate code=(code<<1)|bit,
    # first (shortest) MSB match wins (prefix-free in MSB order).
    syms = []
    for j in range(count):
        li = (start_idx + j) & 7
        ln = lanes[li]
        code, hit = 0, None
        for L in range(1, maxlen + 1):
            code = (code << 1) | ln.read(1)
            d = canon.get(L)
            if d is not None and code in d:
                hit = (L, d[code])
                break
        assert hit is not None, (li, ln.p, j)
        L, s = hit
        C[li] += L
        lastL[li] = L
        syms.append(s)
    return syms

def canon_msbmap(lengths, maxlen):
    cnt = Counter(l for l in lengths if l > 0)
    code = 0
    msbmap = {}
    for L in range(1, maxlen + 1):
        d = {}
        for sym in sorted(s for s, l in enumerate(lengths) if l == L):
            d[code] = sym
            code += 1
        if d:
            msbmap[L] = d
        code <<= 1
    return msbmap

def parse_cell(inp, out, p):
    blk = bytes(out[:p['blklen']]) if 'blklen' in p else bytes(out)
    # single-block: block ends before END tag
    if blk[-1] == 0xFF:
        blk = blk[:-1]
    assert blk[0] == 0x01
    bo, fo = p['bo'], p['fo']
    region = blk[bo:fo]
    ib, lanebytes, isize = invert(region)
    lanes = [Lane(b) for b in lanebytes]
    C = [0] * 8
    lastL = [None] * 8
    # header from lane 0
    meta = [lanes[0].read(3) for _ in range(11)]
    C[0] += 33
    lanes[0].read(0)
    bitmap = lanes[0].read(32)
    C[0] += 32
    assert bitmap != 0
    mk = kraft(meta, 5)
    degen = sum(1 for l in meta if l > 0) == 1
    if degen:
        sole = next(s for s, l in enumerate(meta) if l > 0)
        mrev = {1: {0: sole, 1: sole}}
        # consume 1 bit per length-symbol via generic path needs revmap shape
    else:
        assert mk == 32, (meta, mk)
        mrev = canon_msbmap(meta, 5)
    used = 8 * bin(bitmap).count('1')
    if degen:
        lensyms = []
        for j in range(used):
            li = j & 7
            lanes[li].read(1)
            C[li] += 1
            lastL[li] = 1
            lensyms.append(sole)
    else:
        lensyms = decode_stream(lanes, mrev, 5, used, 0, C, lastL)
    lengths = [0] * 256
    it = iter(lensyms)
    for g in range(32):
        if (bitmap >> g) & 1:
            for b in range(8):
                lengths[8 * g + b] = next(it)
    maink = kraft(lengths, 10)
    assert maink == 1024, maink
    maxlen = max(lengths)
    trev = canon_msbmap(lengths, 10)
    lit = decode_stream(lanes, trev, 10, p['litc'], used, C, lastL)
    L = [len(b) for b in lanebytes]
    rows = []
    for i in range(8):
        k = 8 * L[i] - C[i]
        m = C[i] & 7
        fb = lanebytes[i][-1] if L[i] else 0
        P = (fb >> m) if (L[i] and k > 0) else 0
        padbit0 = (fb >> m) & 1 if (L[i] and k > 0) else 0
        listed = (lastL[i], k) in BTAB
        rows.append(dict(lane=i, L=L[i], C=C[i], m=m, k=k, lastL=lastL[i],
                         listed=listed, B=BTAB.get((lastL[i], k), 0),
                         P=P, fb='%02x' % fb, padbit0=padbit0))
    # input-multiset submultiset check
    from collections import Counter as Cnt
    ci, cl = Cnt(inp), Cnt(lit)
    submult = all(cl[s] <= ci[s] for s in cl)
    return dict(ib=ib, isize=isize, meta=meta, bitmap='%08x' % bitmap,
                used=used, degen=degen, maxlen=maxlen, lithex=bytes(lit).hex(),
                lensdist=dict(sorted(Cnt(l for l in lengths if l > 0).items())),
                syms=len(lit), submult=submult, lanes=rows,
                lane_hex=[b.hex() for b in lanebytes])
