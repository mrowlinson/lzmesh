#!/usr/bin/env python3
"""divparse.py — own container/block parser from docs/02 S2+S3.9 (allowed read). no lane reader."""
import struct, sys

def u16(b, o): return struct.unpack_from('<H', b, o)[0]
def u32(b, o): return struct.unpack_from('<I', b, o)[0]

def walk(enc):
    """block walk per S2.8. returns list of (tag, pos, adv, fields) + endpos."""
    out, pos, n = [], 0, len(enc)
    while True:
        if pos >= n: return out, None, 'overrun'
        tag = enc[pos]
        if tag == 0xFF: return out, pos, 'ok'
        if tag == 0x00:
            if pos + 5 > n: return out, pos, 'trunc-raw-hdr'
            ds = u32(enc, pos + 1)
            out.append(('raw', pos, 5 + ds, {'decoded_size': ds}))
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n: return out, pos, 'trunc-cmp-hdr'
            ds, bit, foot = u32(enc, pos + 1), u16(enc, pos + 5), u16(enc, pos + 7)
            out.append(('cmp', pos, foot + 10, {'decoded_size': ds, 'bit': bit, 'foot': foot}))
            pos += foot + 10
        else:
            return out, pos, f'badtag-{tag:02x}'

def parse_cmp(enc, pos, f):
    """footer + modes + byte-region cursor. token/len/dist bytes iff RAW/REPEAT."""
    foot, bit = f['foot'], f['bit']
    base = pos
    fl = u16(enc, base + foot); tc = u16(enc, base + foot + 2)
    lc = u16(enc, base + foot + 4); litc = u16(enc, base + foot + 6); dc = u16(enc, base + foot + 8)
    modes = [(fl >> (3 * i)) & 7 for i in range(4)]
    names = ['lit', 'tok', 'len', 'dst']
    counts = [litc, tc, lc, dc]
    cur, br_end = base + 9, base + bit
    got = {}
    ok = True
    for i in range(4):
        m, c = modes[i], counts[i]
        if m == 0:  # RAW
            got[names[i]] = bytes(enc[cur:cur + c]); cur += c
        elif m == 1:  # REPEAT
            got[names[i]] = bytes(enc[cur:cur + 1]) if c > 0 else b''
            cur += 1 if c > 0 else 0
        else:
            got[names[i]] = None  # HUFFMAN in lanes
        if cur > br_end: ok = False
    return {'flags': fl, 'modes': dict(zip(names, modes)), 'tc': tc, 'lc': lc,
            'litc': litc, 'dc': dc, 'got': got, 'cur_ok': ok, 'bit': bit,
            'foot': foot, 'region': foot - bit}

def decode_tok(t):
    lit_short = (t >> 6) & 3; new = (t >> 5) & 1
    if new: return {'t': t, 'lit': lit_short, 'new': 1, 'len5': t & 31}
    return {'t': t, 'lit': lit_short, 'new': 0, 'rep': (t >> 3) & 3, 'len3': t & 7}

def expand_rep(got_byte, count):
    return got_byte * count if got_byte else b''

def first_diff(a, b):
    n = min(len(a), len(b))
    for i in range(n):
        if a[i] != b[i]: return i
    return n if len(a) != len(b) else -1

def hexctx(b, o, w=16):
    o = max(0, o); return ' '.join(f'{x:02x}' for x in b[o:o + w])

if __name__ == '__main__':
    for p in sys.argv[1:]:
        b = open(p, 'rb').read()
        blks, end, st = walk(b)
        print(f'== {p} len={len(b)} walk={st} end={end} nblk={len(blks)}')
        for kind, pos, adv, f in blks:
            if kind == 'raw':
                print(f'  raw@{pos} dec={f["decoded_size"]} adv={adv}')
            else:
                try:
                    c = parse_cmp(b, pos, f)
                except Exception as ex:
                    print(f'  cmp@{pos} PARSE-FAIL {ex} hdr={f}'); continue
                print(f'  cmp@{pos} dec={f["decoded_size"]} bit={c["bit"]} foot={c["foot"]} region={c["region"]} flags={c["flags"]:04x} modes={c["modes"]} tc={c["tc"]} lc={c["lc"]} litc={c["litc"]} dc={c["dc"]} curok={c["cur_ok"]}')
                for k in ('lit', 'tok', 'len', 'dst'):
                    v = c['got'][k]
                    if v is None: print(f'    {k}: HUF'); continue
                    if k == 'tok':
                        toks = expand_rep(v, c['tc']) if c['modes']['tok'] == 1 else v
                        ds = [decode_tok(x) for x in toks[:12]]
                        print(f'    tok: {v.hex() if len(v)<=16 else v[:16].hex()+"…"} n={len(toks)} {ds}')
                    else:
                        print(f'    {k}: {v.hex() if len(v)<=64 else v[:64].hex()+"…"} n={len(v)}')
