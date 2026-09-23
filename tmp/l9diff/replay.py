#!/usr/bin/env python3
"""replay.py — replay RAW-token parse to input offsets; enumerate distance candidates.
Usage: replay.py <logfile> <inputfile> [L5|L9|both]
Verifies: total == inlen; each match len consistent; lists candidate distances per token
consistent with (input bytes, len, distance symbol if RAW distances).
"""
import re, sys

def parse_log(path, label):
    txt = open(path).read()
    m = re.search(rf'\[{label} blk@0\] dec=(\d+) bo=(\d+) fo=(\d+) flags=0x([0-9a-f]+) modes=([A-Z/]+) counts t=(\d+) len=(\d+) lit=(\d+) dis=(\d+)', txt)
    if not m:
        return None
    dec, bo, fo, flags, modes, tc, lc, litc, dc = m.groups()
    modes = modes.split('/')
    def get(kind):
        mm = re.search(rf'\[{label}\] {kind}\((?:RAW|REPEAT),\d+\): ([0-9a-f ]+?)(?: \.\.\.|$)', txt, re.M)
        if not mm:
            return None
        return bytes(int(x, 16) for x in mm.group(1).split())
    toks = get('tok'); lens = get('lenbytes'); dis = get('dis')
    # dis lines have annotations "(sb=..)"; strip non-hex tokens
    mm = re.search(rf'\[{label}\] dis\((?:RAW|REPEAT),\d+\): (.+)$', txt, re.M)
    if mm:
        raw = mm.group(1)
        dis = bytes(int(x, 16) for x in re.findall(r'\b[0-9a-f]{2}\b', raw))
    return dict(dec=int(dec), modes=modes, tc=int(tc), lc=int(lc), litc=int(litc), dc=int(dc),
                toks=toks, lens=lens, dis=dis)

def replay(info, data):
    """Returns list of events: ('lit1',0,1) then per token (lit_s,lit_e, m_s,m_e, nd, rep, tok)."""
    toks, lens = info['toks'], info['lens']
    if toks is None:
        return None
    n = info['tc']
    if info['modes'][1] == 'REPEAT':
        toks = bytes([toks[0]]) * n
    if info['modes'][2] == 'REPEAT' and lens is not None:
        pass  # single value repeated; handle via index 0
    li = 0
    def get_len(short, esc):
        nonlocal li
        if short != esc:
            return short
        if lens is None:
            return None
        e = lens[0] if info['modes'][2] == 'REPEAT' else lens[li]; 
        if info['modes'][2] != 'REPEAT':
            li += 1
        if e == 255:
            if info['modes'][2] == 'REPEAT':
                return None
            v = int.from_bytes(lens[li:li+4], 'little'); li += 4
            return esc + v
        return esc + e
    ev = []
    pos = 0
    # first-byte rule
    ev.append(('first', 0, 1)); pos = 1
    di = 0
    for i in range(n):
        t = toks[i]
        lit_s = (t >> 6) & 3; nd = (t >> 5) & 1
        if nd:
            ls = t & 31; lim = 31
            lr = get_len(lit_s, 3); mc = get_len(ls, lim)
            mlen = mc + 2 if mc is not None else None
            ev.append(('tok', i, t, pos, pos + (lr or 0), (pos + (lr or 0)), (pos + (lr or 0) + (mlen or 0)), 1, -1, di))
            pos += (lr or 0) + (mlen or 0); di += 1
        else:
            rep = (t >> 3) & 3; ls = t & 7
            lr = get_len(lit_s, 3); mc = get_len(ls, 7)
            mlen = mc + 2 if mc is not None else None
            ev.append(('tok', i, t, pos, pos + (lr or 0), (pos + (lr or 0)), (pos + (lr or 0) + (mlen or 0)), 0, rep, -1))
            pos += (lr or 0) + (mlen or 0)
    return ev, pos

def sym_to_dset(sym):
    sb = sym >> 3; low = sym & 7
    out = set()
    for suffix in range(1 << sb):
        d = (8 << sb) + low + 8 * suffix - 7
        out.add(d)
    return sb, low, out

def main():
    log, inp = sys.argv[1], sys.argv[2]
    which = sys.argv[3] if len(sys.argv) > 3 else 'both'
    data = open(inp, 'rb').read()
    labels = ['L5', 'L9'] if which == 'both' else [which]
    for lab in labels:
        info = parse_log(log, lab)
        if info is None or info['toks'] is None:
            print(f'{lab}: no RAW tokens'); continue
        r = replay(info, data)
        if r is None:
            print(f'{lab}: replay unavailable'); continue
        ev, endpos = r
        print(f'{lab}: tc={info["tc"]} endpos={endpos} inlen={len(data)} {"OK" if endpos == len(data) else "MISMATCH"}')
        for e in ev:
            if e[0] != 'tok':
                continue
            _, i, t, ls, le, ms, me, nd, rep, di = e
            mlen = me - ms
            if nd == 0:
                print(f'  t[{i}]={t:02x} P={ms} len={mlen} rep={rep} litlen={le-ls}')
                continue
            # enumerate input matches of len>=mlen at ms (cap search)
            cands = []
            lo = max(0, ms - 131072)
            # exact: input[ms:ms+mlen] must equal input[ms-d:ms-d+mlen]
            needle = data[ms:ms+mlen]
            for q in range(lo, ms):
                if data[q:q+mlen] == needle:
                    cands.append(ms - q)
            syminfo = ''
            if info['dis'] is not None and di < len(info['dis']):
                sym = info['dis'][di]
                sb, low, dset = sym_to_dset(sym)
                hit = sorted(set(cands) & dset)
                syminfo = f' sym={sym:02x}(sb={sb},low={low}) cands_in_input={len(cands)} match_sym={hit}'
            else:
                syminfo = f' cands_in_input={len(cands)} dists={sorted(cands)[:12]}{"..." if len(cands) > 12 else ""}'
            print(f'  t[{i}]={t:02x} P={ms} len={mlen} litlen={le-ls}{syminfo}')

if __name__ == '__main__':
    main()
