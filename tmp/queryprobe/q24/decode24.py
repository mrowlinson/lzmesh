# Q24 lane decode: fresh implementation from SPECFINAL-v3 S3.3/S3.5/S3.7/S3.8 +
# S5.6 + U34-Q23-LOG recipe. Single-HUF lit-only cells only.
BTAB = {(7,6):32,(7,7):96,(9,4):8,(9,5):8,(9,6):8,(9,7):72,
        (10,4):8,(10,5):8,(10,6):40,(10,7):40}

def parse_lanes(region):
    ib = region[-1] >> 3
    assert 1 <= ib <= 23, ib
    isize = max(4, (7*ib+12) >> 3)
    idx = region[len(region)-isize:]
    payload = region[:len(region)-isize]
    acc = 0
    for i, b in enumerate(idx):
        acc |= b << (8*i)
    lens = [(acc >> (i*ib)) & ((1 << ib)-1) for i in range(7)]
    lens.append(len(payload) - sum(lens))
    assert lens[7] >= 0, lens
    lanes, o = [], 0
    for L in lens:
        lanes.append(payload[o:o+L]); o += L
    assert o == len(payload)
    return lanes, ib, isize

def canon(lengths, maxl):
    # lengths: sym->L (L>0). returns (book[L][val]=sym, kraft_target_ok)
    bylen = {}
    for s, L in lengths.items():
        bylen.setdefault(L, []).append(s)
    book, code = {}, 0
    for L in range(1, maxl+1):
        book[L] = {}
        for s in sorted(bylen.get(L, [])):
            book[L][code] = s; code += 1
        code <<= 1
    kraft = sum(1 << (maxl-L) for L in lengths.values())
    return book, kraft == (1 << maxl)

class LaneRd:
    def __init__(self, data):
        self.d = data; self.p = 0
    def bit(self):
        assert self.p < 8*len(self.d), 'lane-overrun'
        b = (self.d[self.p >> 3] >> (self.p & 7)) & 1
        self.p += 1
        return b
    def raw(self, n):
        v = 0
        for i in range(n):
            v |= self.bit() << i
        return v
    def sym(self, book, maxl):
        v = 0
        for L in range(1, maxl+1):
            v = (v << 1) | self.bit()
            if v in book[L]:
                return book[L][v], L, v
        raise AssertionError('no-code')

def decode_cell(out, footer):
    ds, bo, fo = footer['ds'], footer['bo'], footer['fo']
    aux = out[9:bo]
    region = out[bo:fo]
    lanes, ib, isize = parse_lanes(region)
    rd = [LaneRd(l) for l in lanes]
    C = [0]*8
    last = [None]*8  # (phase, sym, L, val)
    # phase 1: lane0 meta + bitmap
    metalen = [rd[0].raw(3) for _ in range(11)]
    bitmap = rd[0].raw(32)
    assert bitmap != 0
    C[0] = rd[0].p
    pop = bin(bitmap).count('1')
    used = 8*pop
    mbook, mok = canon({s: metalen[s] for s in range(11) if metalen[s] > 0}, 5)
    # phase 2: lengths round-robin
    lens = []
    for i in range(used):
        s, L, v = rd[i % 8].sym(mbook, 5)
        lens.append(s); C[i % 8] = rd[i % 8].p; last[i % 8] = ('len', s, L, v)
    # phase 3: scatter ascending
    mainlen = [0]*256
    k = 0
    for g in range(32):
        if bitmap & (1 << g):
            for j in range(8):
                mainlen[8*g+j] = lens[k]; k += 1
    assert k == used
    main = {s: mainlen[s] for s in range(256) if mainlen[s] > 0}
    maxl = max(main.values())
    hbook, hok = canon(main, 10)
    # phase 4: litc symbols round-robin from lane0
    litc = footer['litc']
    syms = []
    for j in range(litc):
        s, L, v = rd[j % 8].sym(hbook, 10)
        syms.append(s); C[j % 8] = rd[j % 8].p; last[j % 8] = ('main', s, L, v)
    # per-lane pads
    laneres = []
    for i in range(8):
        m = C[i] & 7
        kk = (-C[i]) & 7
        lastL = last[i][2]
        lb = lanes[i][-1] if len(lanes[i]) else 0
        P = ((lb >> m) & ((1 << kk)-1)) if kk else 0
        laneres.append({'C': C[i], 'm': m, 'k': kk, 'lastL': lastL,
                        'P': P, 'B': BTAB.get((lastL, kk)),
                        'phase': last[i][0], 'llen': len(lanes[i]),
                        'lastbyte': lb})
    # slice-checks: last code bits + P recompute
    for i in range(8):
        ph, s, L, v = last[i]
        book = mbook if ph == 'len' else hbook
        vv = 0
        for p in range(C[i]-L, C[i]):
            vv = (vv << 1) | ((lanes[i][p >> 3] >> (p & 7)) & 1)
        assert vv == v and book[L][vv] == s, (i, ph, s, L)
    return {'ib': ib, 'isize': isize, 'metalen': metalen, 'bitmap': bitmap,
            'pop': pop, 'used': used, 'mok': mok, 'hok': hok, 'maxl': maxl,
            'lits': bytes(syms), 'lanes': laneres, 'aux': aux,
            'lensdist': {L: list(main.values()).count(L) for L in sorted(set(main.values()))}}

def parse_aux(aux, footer):
    # fetch order lit,tok,len,dist; lit HUFFMAN (no aux). REPEAT=1B const, RAW=count bytes.
    m1, m2, m3, m4 = footer['m1'], footer['m2'], footer['m3'], footer['m4']
    tc, lc, dc = footer['tc'], footer['lc'], footer['dc']
    o, d = 0, {}
    def take(n):
        nonlocal o
        b = aux[o:o+n]; o += n; return b
    if m2 == 1: d['tokc'] = take(1)[0]
    elif m2 == 0: d['tokb'] = take(tc)
    else: raise AssertionError('tok-HUF')
    if m3 == 1: d['lenc'] = take(1)[0]
    elif m3 == 0: d['lenb'] = take(lc)
    else: raise AssertionError('len-HUF')
    if m4 == 1: d['distc'] = take(1)[0]
    elif m4 == 0: d['distb'] = take(dc)
    else: raise AssertionError('dist-HUF')
    assert o == len(aux), (o, len(aux))
    return d

def replay(dec, footer, oracle_out):
    # all-rep path (dc==0): tok const or bytes; len bytes cursor; +2 terminator clamp.
    ds, tc = footer['ds'], footer['tc']
    lits = dec['lits']
    auxd = parse_aux(dec['aux'], footer)
    toks = ([auxd['tokc']]*tc) if 'tokc' in auxd else list(auxd['tokb'])
    if 'lenc' in auxd: lenb = [auxd['lenc']]*footer['lc']
    else: lenb = list(auxd['lenb'])
    lc_cur, lit_cur = 0, 0
    out = bytearray()
    out.append(lits[0]); lit_cur = 1
    def takelen():
        nonlocal lc_cur
        b = lenb[lc_cur]; lc_cur += 1; return b
    for t in toks:
        lit = (t >> 6) & 3; sel = (t >> 3) & 7; sh = t & 7
        assert not (sel & 4), 'new-dist'
        if lit != 3: lit_run = lit
        else:
            e = takelen()
            if e != 255: lit_run = 3 + e
            else:
                u = takelen() | (takelen() << 8) | (takelen() << 16) | (takelen() << 24)
                lit_run = 3 + u
        out += lits[lit_cur:lit_cur+lit_run]; lit_cur += lit_run
        if sh != 7: mc = sh
        else:
            e = takelen()
            if e != 255: mc = 7 + e
            else:
                u = takelen() | (takelen() << 8) | (takelen() << 16) | (takelen() << 24)
                mc = 7 + u
        ml = mc + 2
        d = 1  # dc==0: recents init {1,1,1,1}, rep-only, MTF holds all-1
        # proper match copy (may overlap)
        start = len(out)
        for i in range(ml):
            out.append(out[start-d+i])
    # terminator +2 clamp: raw total may exceed ds by 2
    raw_total = len(out)
    out = bytes(out[:ds])
    return {'byteexact': out == oracle_out, 'raw_total': raw_total,
            'lc_used': lc_cur, 'lit_used': lit_cur, 'selset': sorted(set((t >> 3) & 7 for t in toks))}

def pad1(dec, footer):
    # RULE-PAD1: padbit0 == 1 iff suffix-assigned ((dc>=8) or lane<dc))
    dc = footer['dc']
    rows = []
    for i, L in enumerate(dec['lanes']):
        if L['k'] == 0:
            rows.append(None); continue
        # file bit m of lane final byte
        import math
        lb = L.get('lastbyte', 0)
        bit0 = (lb >> L['m']) & 1
        pred = 1 if (dc >= 8 or i < dc) else 0
        rows.append({'bit0': bit0, 'pred': pred, 'hit': bit0 == pred})
    return rows
