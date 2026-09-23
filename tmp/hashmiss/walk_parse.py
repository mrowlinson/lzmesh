#!/usr/bin/env python3
"""walk_parse.py — own framing walk + RAW/REPEAT token decode. No repo contact.
Usage: walk_parse.py <encoded.bin> <orig_len>
Prints walk verification + per-block footer/modes + token decisions where readable.
Exit 0 if walk exact, 1 otherwise.
"""
import struct
import sys

def u32le(b, o): return struct.unpack_from('<I', b, o)[0]
def u16le(b, o): return struct.unpack_from('<H', b, o)[0]

MODE = {0: 'RAW', 1: 'REPEAT', 2: 'HUFFMAN'}

def walk(src):
    pos = 0
    blocks = []
    n = len(src)
    while True:
        if pos >= n:
            return blocks, False, f"ran off end pos={pos} n={n}"
        tag = src[pos]
        if tag == 0xFF:
            if pos != n - 1:
                return blocks, False, f"terminator at {pos} but n={n} trailing={n-1-pos}"
            blocks.append({'type': 'END', 'off': pos})
            return blocks, True, "ok"
        elif tag == 0x00:
            if pos + 5 > n:
                return blocks, False, "trunc raw hdr"
            ds = u32le(src, pos + 1)
            if ds == 0:
                return blocks, False, "raw ds==0"
            blocks.append({'type': 'RAW', 'off': pos, 'ds': ds, 'blen': 5 + ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n:
                return blocks, False, "trunc comp hdr"
            ds = u32le(src, pos + 1)
            bo = u16le(src, pos + 5)
            fo = u16le(src, pos + 7)
            if not (bo >= 9 and bo <= fo and fo + 10 <= n - pos):
                return blocks, False, f"bad offsets bo={bo} fo={fo} pos={pos} n={n}"
            blocks.append({'type': 'COMP', 'off': pos, 'ds': ds, 'bo': bo, 'fo': fo,
                           'blen': fo + 10})
            pos += fo + 10
        else:
            return blocks, False, f"bad tag 0x{tag:02x} at {pos}"

def parse_comp(src, blk):
    off = blk['off']
    bo = blk['bo']; fo = blk['fo']; ds = blk['ds']
    fbase = off + fo
    flags, tc, lc, litc, dc = struct.unpack_from('<HHHHH', src, fbase)
    modes = [(flags >> (3*i)) & 7 for i in range(4)]
    res = {'flags': flags, 'tc': tc, 'lc': lc, 'litc': litc, 'dc': dc,
           'modes': modes, 'ds': ds, 'off': off, 'bo': bo, 'fo': fo}
    # byte region cursor
    cur = off + 9
    bend = off + bo
    counts = [litc, tc, lc, dc]
    payloads = []
    for si in range(4):
        m = modes[si]; c = counts[si]
        if m == 0:  # RAW
            payloads.append(bytes(src[cur:cur+c]) if c else b'')
            cur += c
        elif m == 1:  # REPEAT
            if c == 0:
                payloads.append(b'')
            else:
                payloads.append(bytes(src[cur:cur+1]))
                cur += 1
        elif m == 2:  # HUFFMAN
            payloads.append(None)
        else:
            res['error'] = f"reserved mode {m} substream {si}"
            return res
        if cur > bend:
            res['error'] = f"byte cursor overrun at substream {si}"
            return res
    res['byte_used'] = cur - (off+9)
    res['byte_avail'] = bend - (off+9)
    res['lit_payload'] = payloads[0]
    res['tok_payload'] = payloads[1]
    res['len_payload'] = payloads[2]
    res['dist_payload'] = payloads[3]
    res['bit_region'] = bend - (off+fo)  # negative or zero; actual = fo-bo
    res['bit_size'] = fo - bo
    return res

def expand_payload(payload, mode, count):
    if payload is None: return None
    if mode == 0: return payload
    if mode == 1:
        if count == 0: return b''
        return payload * count
    return None

def decode_tokens(tok_bytes, length_bytes):
    """tok_bytes: expanded token array; length_bytes: expanded length array.
    Returns (tokens_decoded, length_cursor_end, error). Each token dict."""
    if tok_bytes is None or length_bytes is None:
        return None, None, "HUFFMAN present"
    toks = []
    lcur = 0
    ln = len(length_bytes)
    for ti, tok in enumerate(tok_bytes):
        lit_short = (tok >> 6) & 3
        new_dist = (tok >> 5) & 1
        if new_dist == 0:
            rep = (tok >> 3) & 3
            len_short = tok & 7
            lim = 7
        else:
            rep = None
            len_short = tok & 0x1F
            lim = 31
        # literal_run
        if lit_short != 3:
            lit_run = lit_short
        else:
            if lcur >= ln:
                return toks, lcur, f"len underflow lit tok{ti}"
            extra = length_bytes[lcur]; lcur += 1
            if extra == 255:
                if lcur + 4 > ln:
                    return toks, lcur, f"len32 underflow lit tok{ti}"
                extra = struct.unpack_from('<I', length_bytes, lcur)[0]; lcur += 4
            lit_run = 3 + extra
        # match
        if len_short != lim:
            mcode = len_short
        else:
            if lcur >= ln:
                return toks, lcur, f"len underflow match tok{ti}"
            extra = length_bytes[lcur]; lcur += 1
            if extra == 255:
                if lcur + 4 > ln:
                    return toks, lcur, f"len32 underflow match tok{ti}"
                extra = struct.unpack_from('<I', length_bytes, lcur)[0]; lcur += 4
            mcode = lim + extra
        mlen = mcode + 2
        toks.append({'tok': tok, 'lit': lit_run, 'mlen': mlen,
                     'new': new_dist, 'rep': rep})
    return toks, lcur, None

def main():
    if len(sys.argv) != 3:
        print("usage: walk_parse.py <enc> <orig_len>", file=sys.stderr)
        return 2
    src = open(sys.argv[1], 'rb').read()
    orig = int(sys.argv[2])
    blocks, ok, msg = walk(src)
    sds = sum(b.get('ds', 0) for b in blocks if b['type'] in ('RAW', 'COMP'))
    nraw = sum(1 for b in blocks if b['type'] == 'RAW')
    ncomp = sum(1 for b in blocks if b['type'] == 'COMP')
    print(f"walk_ok={ok} msg={msg} blocks={len(blocks)} raw={nraw} comp={ncomp} sum_ds={sds} orig={orig} enc={len(src)}")
    if not ok or sds != orig:
        print(f"WALK_FAIL sum_ds={sds} orig={orig}")
        return 1
    # replay global pos
    gpos = 0
    first_done = False
    for bi, b in enumerate(blocks):
        if b['type'] == 'END':
            print(f"b{bi} END off={b['off']}")
        elif b['type'] == 'RAW':
            print(f"b{bi} RAW off={b['off']} ds={b['ds']} gpos=[{gpos},{gpos+b['ds']})")
            gpos += b['ds']
            if not first_done:
                first_done = True  # first byte inside raw, no token rule
        else:
            p = parse_comp(src, b)
            if 'error' in p:
                print(f"b{bi} COMP off={b['off']} ds={b['ds']} PARSE_ERR {p['error']}")
                gpos += b['ds']
                continue
            mn = [MODE.get(m, f"R{m}") for m in p['modes']]
            print(f"b{bi} COMP off={b['off']} ds={b['ds']} bo={b['bo']} fo={b['fo']} "
                  f"flags=0x{p['flags']:04x} tc={p['tc']} lc={p['lc']} litc={p['litc']} dc={p['dc']} "
                  f"modes={mn[0]}/{mn[1]}/{mn[2]}/{mn[3]} byte_used={p['byte_used']}/{p['byte_avail']} bit={p['bit_size']}")
            tb = expand_payload(p['tok_payload'], p['modes'][1], p['tc'])
            lb = expand_payload(p['len_payload'], p['modes'][2], p['lc'])
            if tb is None or lb is None:
                print(f"  tokens: UNREADABLE (HUFFMAN tok={mn[1]} len={mn[2]})")
                gpos += b['ds']
                continue
            toks, lcur, err = decode_tokens(tb, lb)
            if err:
                print(f"  token_decode_err: {err} decoded={len(toks) if toks else 0}")
                gpos += b['ds']
                continue
            print(f"  tokens_readable={len(toks)} len_used={lcur}/{len(lb)}")
            # replay within block
            cur = gpos
            # first-byte rule
            if not first_done:
                if p['litc'] == 0:
                    print("  FIRST_BYTE_VIOLATION litc==0")
                else:
                    cur += 1
                    print(f"  first_byte: gpos {gpos}->{cur}")
                first_done = True
            exp = gpos + b['ds']
            for ti, t in enumerate(toks):
                mend = cur + t['lit'] + t['mlen']
                tag = ""
                if mend > exp and ti == len(toks)-1:
                    tag = f"CLAMPED(+{mend-exp} phantom)"
                    mend = exp
                elif t['mlen']==2 and ti==len(toks)-1:
                    tag = "TERM?"
                print(f"    t{ti} tok=0x{t['tok']:02x} lit={t['lit']} mlen={t['mlen']} new={t['new']} rep={t['rep']} covers=[{cur},{mend}) {tag}")
                cur = min(cur + t['lit'] + t['mlen'], exp)
            print(f"  replay_end={cur} expected={exp} {'OK' if cur==exp else 'MISMATCH'} len_end={lcur}/{len(lb)} {'OK' if lcur==len(lb) else 'MISMATCH'}")
            gpos = exp
    print(f"final_gpos={gpos} orig={orig} {'OK' if gpos==orig else 'FAIL'}")
    return 0 if gpos == orig else 1

if __name__ == '__main__':
    sys.exit(main())
