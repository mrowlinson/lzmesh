#!/usr/bin/env python3
"""R8: L0 frame parser (from lzmesh_enc.c emit/layout knowledge) + per-block walk.
Block: RAW(0x00)+u32ds+payload | COMP(0x01)+u32ds+u16bo+u16fo ... +footer10B; END=0xFF last.
HUF table extract: index(last byte>>3=ib)->lanes; lane0: 11x3b meta + 32b bitmap;
vals dealt i%8 meta-coded; sym canon lens. No symbol-payload decode needed.
"""
import json
import os
import sys
from collections import Counter

FORE = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/results/encbatt-r8foren'

def u16le(b, o):
    return b[o] | (b[o + 1] << 8)

def u32le(b, o):
    return b[o] | (b[o + 1] << 8) | (b[o + 2] << 16) | (b[o + 3] << 24)

def split_blocks(buf):
    """returns list of dicts + trailing-end-ok flag."""
    blks = []
    o = 0
    n = len(buf)
    while o < n:
        tag = buf[o]
        if tag == 0xFF:
            return blks, (o == n - 1)
        if tag == 0x00:
            ds = u32le(buf, o + 1)
            blks.append({'tag': 'RAW', 'ds': ds, 'off': o, 'len': 5 + ds})
            o += 5 + ds
        elif tag == 0x01:
            ds = u32le(buf, o + 1)
            bo = u16le(buf, o + 5)
            fo = u16le(buf, o + 7)
            foot = o + fo
            modes = u16le(buf, foot)
            lit_m = modes & 7
            kind = 'RUN' if fo == bo else 'HUF'
            blks.append({'tag': 'COMP', 'kind': kind, 'lit_m': lit_m,
                         'ds': ds, 'bo': bo, 'fo': fo, 'off': o,
                         'len': fo + 10, 'modes': modes,
                         'tokc': u16le(buf, foot + 2), 'lenc': u16le(buf, foot + 4),
                         'litc': u16le(buf, foot + 6), 'distc': u16le(buf, foot + 8)})
            o += fo + 10
        else:
            return blks, False
    return blks, False

def canon_codes(lens, maxlen):
    code = 0
    prev = 0
    codes = {}
    for ln in range(1, maxlen + 1):
        for s in sorted(i for i, l in enumerate(lens) if l == ln):
            code <<= (ln - prev)
            prev = ln
            # bit-reverse, LSB-first
            r = 0
            c = code
            for _ in range(ln):
                r = (r << 1) | (c & 1)
                c >>= 1
            codes[s] = (r, ln)
            code += 1
    return codes

class BitReader:
    def __init__(self, data):
        self.d = data
        self.p = 0
        self.nbits = len(data) * 8
    def get(self, n):
        v = 0
        for i in range(n):
            if self.p >= self.nbits:
                raise IndexError('bit overrun')
            if (self.d[self.p >> 3] >> (self.p & 7)) & 1:
                v |= (1 << i)
            self.p += 1
        return v

def huf_table(buf, blk):
    """Extract (mlens, bitmap, vals, symlens) from HUF-COMP block. Raises on failure."""
    o = blk['off']
    bo = o + blk['bo']
    fo = o + blk['fo']
    # index: last byte of index region = fo-1
    ib = buf[fo - 1] >> 3
    if ib < 1 or ib > 23:
        raise ValueError(f'ib={ib}')
    idxsz = max(4, (7 * ib + 12) >> 3)
    idxbase = fo - idxsz
    lanes = []
    bit = 0
    for f in range(7):
        v = 0
        for b in range(ib):
            p = idxbase + ((bit + b) >> 3)
            if (buf[p] >> ((bit + b) & 7)) & 1:
                v |= (1 << b)
        bit += ib
        lanes.append(v)
    payload = fo - bo - idxsz
    # payload = fo-bo-idxsz (relative); lanes are byte lens
    lanes.append(payload - sum(lanes))
    if lanes[7] < 0:
        raise ValueError('lane7neg')
    base = bo
    laneoff = []
    s = 0
    for L in lanes:
        laneoff.append(base + s)
        s += L
    if base + s != idxbase:
        raise ValueError('lanesum')
    rd = [BitReader(buf[laneoff[k]:laneoff[k] + lanes[k]]) for k in range(8)]
    mlens = [rd[0].get(3) for _ in range(11)]
    if any(m > 7 for m in mlens):
        raise ValueError('mlens')
    bm = rd[0].get(32)
    if bm == 0:
        raise ValueError('bm0')
    used = bin(bm).count('1') * 8
    mcodes = canon_codes(mlens + [0] * 0, 5)
    # invert meta codes: (code,len)->val ; canon_codes skips zero-lens
    inv = {}
    for v, (c, l) in mcodes.items():
        inv[(c, l)] = v
    maxl = max(mlens)
    vals = []
    for i in range(used):
        k = i & 7
        c = 0
        for l in range(1, maxl + 1):
            c |= (rd[k].get(1) << (l - 1))
            if (c, l) in inv:
                vals.append(inv[(c, l)])
                break
        else:
            raise ValueError('valcode')
    symlens = [0] * 256
    vi = 0
    for g in range(32):
        if bm & (1 << g):
            for j in range(8):
                symlens[g * 8 + j] = vals[vi]
                vi += 1
    return {'mlens': mlens, 'bm': bm, 'used': used, 'vals': vals,
            'symlens': symlens, 'lanes': lanes, 'ib': ib}

def main():
    e00 = json.load(open(os.path.join(FORE, 'e00.json')))
    multis = set(json.load(open(os.path.join(FORE, 'multis.json'))))
    vecdir = '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/portrepo/results/encbatt-r7'
    # locate vectors: shard*/vectors/<input>-0xe00.bin
    import glob
    vmap = {}
    for v in glob.glob(vecdir + '/shard*/vectors/*-0xe00.bin'):
        vmap[os.path.basename(v)[:-len('-0xe00.bin')]] = v
    print(f'cells={len(e00)} multis={len(multis)} vecs={len(vmap)}')
    # 1) block-parse all outputs
    parse_fail = []
    blkstats = Counter()
    for tag in e00:
        for ext in ('.o', '.p'):
            b = open(os.path.join(FORE, tag + ext), 'rb').read()
            blks, endok = split_blocks(b)
            if not endok:
                parse_fail.append((tag, ext))
            blkstats[(ext, len(blks))] += 1
    print('parse_fail:', parse_fail[:10], 'n=', len(parse_fail))
    # 2) per-block walk on multis
    w = Counter()
    tie_c = rule_c = kind_c = 0
    tie_ex = []
    for tag in sorted(multis):
        data = open(vmap[tag], 'rb').read()
        ob = open(os.path.join(FORE, tag + '.o'), 'rb').read()
        pb = open(os.path.join(FORE, tag + '.p'), 'rb').read()
        oblks, _ = split_blocks(ob)
        pblks, _ = split_blocks(pb)
        ods = [b['ds'] for b in oblks]
        pds = [b['ds'] for b in pblks]
        if ods != pds:
            w['sched-diff'] += 1
            continue
        w['sched-same'] += 1
        off = 0
        for i, (oB, pB) in enumerate(zip(oblks, pblks)):
            bs = oB['ds']
            blkdata = data[off:off + bs]
            off += bs
            ot = oB['tag'] + (('/' + oB['kind']) if oB['tag'] == 'COMP' else '')
            pt = pB['tag'] + (('/' + pB['kind']) if pB['tag'] == 'COMP' else '')
            if ot != pt:
                w['kind-diff'] += 1
                kind_c += 1
                continue
            if ot == 'RAW':
                w['raw-ident' if ob[oB['off']:oB['off'] + oB['len']] == pb[pB['off']:pB['off'] + pB['len']] else 'raw-BYTESDIFF'] += 1
                continue
            if ot == 'COMP/RUN':
                w['run-ident' if ob[oB['off']:oB['off'] + oB['len']] == pb[pB['off']:pB['off'] + pB['len']] else 'run-BYTESDIFF'] += 1
                continue
            # HUF pair
            if ob[oB['off']:oB['off'] + oB['len']] == pb[pB['off']:pB['off'] + pB['len']]:
                w['huf-ident'] += 1
                continue
            try:
                ot5 = huf_table(ob, oB)
                pt5 = huf_table(pb, pB)
            except Exception as e:
                w['huf-parsefail'] += 1
                continue
            ol = ot5['symlens']
            pl = pt5['symlens']
            f = Counter(blkdata)
            odata = sum(f[s] * ol[s] for s in f)
            pdata = sum(f[s] * pl[s] for s in f)
            if ol == pl:
                w['huf-symident'] += 1  # same table, diff = meta/packing/len
            elif odata == pdata:
                w['huf-TIE'] += 1
                tie_c += 1
                if len(tie_ex) < 8:
                    diffs = [(s, ol[s], pl[s]) for s in range(256) if ol[s] != pl[s]]
                    tie_ex.append((tag, i, bs, len(diffs), diffs[:8]))
            else:
                w['huf-RULEMISS'] += 1
                rule_c += 1
    print('walk:', dict(w))
    print(f'TIE blocks={tie_c} RULEMISS blocks={rule_c} KIND blocks={kind_c}')
    for t in tie_ex:
        print('  tie:', t)

if __name__ == '__main__':
    main()
