"""Q25 lane decode: TRUE-parse single-HUF L00 cells -> per-lane (C,lastL,k,m,P).
Framing per SPECFINAL S3.3/S3.8 + Q24-LOG sec3 sketch. No port contact."""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

HERE = os.path.dirname(os.path.abspath(__file__))
BTAB = {(7, 6): 32, (7, 7): 96, (9, 4): 8, (9, 5): 8, (9, 6): 8, (9, 7): 72,
        (10, 4): 8, (10, 5): 8, (10, 6): 40, (10, 7): 40}

class BitLane:
    def __init__(self, data):
        self.d = data
        self.pos = 0  # bits consumed
        self.nbits = len(data) * 8
    def get(self, n):
        v = 0
        for j in range(n):
            p = self.pos + j
            b = (self.d[p >> 3] >> (p & 7)) & 1
            v |= (b << j)
        self.pos += n
        return v  # LSB-first value, first-read bit = bit0

def canon_table(lengths, maxlen):
    """lengths[sym]=L (0=unused) -> dict (L,code)->sym, standard ascending."""
    bylen = {}
    for s, L in enumerate(lengths):
        if L:
            bylen.setdefault(L, []).append(s)
    tab = {}
    code = 0
    for L in range(1, maxlen + 1):
        for s in sorted(bylen.get(L, [])):
            tab[(L, code)] = s
            code += 1
        code <<= 1
    return tab

def kraft_ok(lengths, maxlen):
    return sum(1 << (maxlen - L) for L in lengths if L) == (1 << maxlen)

def decode_sym(lane, tab, maxlen):
    """Shortest-first match; wire LSB-first accumulated MSB-first."""
    cand = 0
    for L in range(1, maxlen + 1):
        p = lane.pos
        b = (lane.d[p >> 3] >> (p & 7)) & 1
        cand = (cand << 1) | b
        lane.pos += 1
        s = tab.get((L, cand))
        if s is not None:
            return s, L
    raise ValueError('no match at bit %d' % lane.pos)

def lane_geometry(block, bo, fo):
    region = block[bo:fo]
    ib = region[-1] >> 3
    assert 1 <= ib <= 23, 'ib %d' % ib
    idx_size = max(4, (7 * ib + 12) >> 3)
    payload = region[:len(region) - idx_size]
    idx = region[len(region) - idx_size:]
    lens = []
    bit = 0
    for _ in range(7):
        v = 0
        for j in range(ib):
            p = bit + j
            v |= (((idx[p >> 3] >> (p & 7)) & 1) << j)
        bit += ib
        lens.append(v)
    l7 = len(payload) - sum(lens)
    assert l7 >= 0, 'l7 neg'
    lens.append(l7)
    lanes = []
    off = 0
    for L in lens:
        lanes.append(payload[off:off + L])
        off += L
    assert off == len(payload)
    return lanes, ib, idx_size

def decode_cell(row):
    blob = bytes.fromhex(row['out_hex'])
    assert blob[:1] == b'\x01'
    blklen = row['blklen']
    block = blob[:blklen]
    bo, fo = row['bo'], row['fo']
    lanes_bytes, ib, idx_size = lane_geometry(block, bo, fo)
    lanes = [BitLane(b) for b in lanes_bytes]
    # lane0 header: 11x3b meta + 32b bitmap
    meta = [lanes[0].get(3) for _ in range(11)]
    assert max(meta) <= 7
    bitmap = lanes[0].get(32)
    assert bitmap != 0
    # degenerate single-value meta -> two 1-bit codes
    nz = [i for i, L in enumerate(meta) if L]
    assert kraft_ok(meta, 5), 'meta kraft %s' % meta
    mtab = canon_table(meta, 5)
    pop = bin(bitmap).count('1')
    used = 8 * pop
    lengths_vals = []
    lastL_len = [None] * 8
    for i in range(used):
        s, L = decode_sym(lanes[i % 8], mtab, 5)
        lengths_vals.append(s)
        lastL_len[i % 8] = L
    # scatter ascending
    mainlen = [0] * 256
    vi = 0
    for g in range(32):
        if (bitmap >> g) & 1:
            for j in range(8):
                mainlen[8 * g + j] = lengths_vals[vi]
                vi += 1
    assert vi == used
    assert kraft_ok(mainlen, 10), 'main kraft'
    maxtab = canon_table(mainlen, 10)
    maxl = max(mainlen)
    litc = row['litc']
    lastL = list(lastL_len)
    syms = []
    for i in range(litc):
        s, L = decode_sym(lanes[i % 8], maxtab, 10)
        syms.append(s)
        lastL[i % 8] = L
    C = [ln.pos for ln in lanes]
    out = []
    for li in range(8):
        L = len(lanes_bytes[li])
        k = 8 * L - C[li]
        assert 0 <= k <= 7, 'lane%d k=%d' % (li, k)
        m = C[li] & 7
        assert k == (-C[li]) & 7
        if k > 0:
            fb = lanes_bytes[li][-1]
            P = (fb >> m) & ((1 << k) - 1)
            pad1 = (fb >> m) & 1
        else:
            P, pad1 = 0, None
        out.append({'lane': li, 'L': L, 'C': C[li], 'lastL': lastL[li],
                    'k': k, 'm': m, 'P': P, 'pad1': pad1})
    return {'lanes': out, 'maxl': maxl, 'ib': ib, 'meta': meta,
            'bitmap': bitmap, 'used': used}

def main():
    rows = json.load(open(os.path.join(HERE, 'sweep25.json')))
    l00 = [r for r in rows if r.get('tc') == 1 and r.get('dc') == 0
           and r.get('m1') == 2 and r.get('m2') != 2 and r.get('m3') != 2
           and r.get('m4') != 2 and r.get('rt_ok') and 'out_hex' in r]
    print('L00 pool:', len(l00))
    arg = sys.argv[1] if len(sys.argv) > 1 else 'trial'
    if arg == 'trial':
        r = l00[0]
        d = decode_cell(r)
        print(r['name'], 'maxl=%d ib=%d used=%d' % (d['maxl'], d['ib'], d['used']))
        print('meta=', d['meta'], 'bitmap=%08x' % d['bitmap'])
        for ln in d['lanes']:
            print(ln)
    else:
        n = int(arg)
        res = []
        for r in l00[:n]:
            try:
                d = decode_cell(r)
                res.append({'name': r['name'], 'ok': True, **d})
            except AssertionError as e:
                res.append({'name': r['name'], 'ok': False, 'err': str(e)[:100]})
        json.dump(res, open(os.path.join(HERE, 'dec25.json'), 'w'))
        ok = sum(1 for x in res if x['ok'])
        print('decoded %d/%d ok' % (ok, len(res)))
        for x in res:
            if not x['ok']:
                print(x['name'], x['err'])

if __name__ == '__main__':
    main()
