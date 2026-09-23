#!/usr/bin/env python3
"""tok.py — own token/length/distance interpreter per 02 S3.9/S3.10/S3.11.
Input: token bytes (hex), length bytes (hex), dist symbol bytes (hex) from walk.py,
       plus counts. Replays token grammar, prints per-token literal_run/match.
Usage: tok.py <tokhex> <lenhex> <disthex>
disthex symbols decoded to (suffix_bits, low3, distance-range) — suffix bits unreadable w/o lanes.
"""
import struct, sys

def parse(tok, lb, dsyms):
    lc = list(lb); cur = 0
    dc = 0
    out = []
    for ti, t in enumerate(tok):
        lit_short = (t >> 6) & 3
        new_dist = (t >> 5) & 1
        if new_dist:
            len_short = t & 0x1F; lim = 31
            rep = None
        else:
            rep = (t >> 3) & 3; len_short = t & 7; lim = 7
        # literal run
        if lit_short != 3:
            lrun = lit_short
        else:
            if cur >= len(lc): lrun = 'TRUNC'; extra = None
            else:
                extra = lc[cur]; cur += 1
                if extra == 255:
                    extra = struct.unpack_from('<I', bytes(lc[cur:cur+4]))[0]; cur += 4
                lrun = 3 + extra
        # match
        if len_short != lim:
            mcode = len_short
        else:
            if cur >= len(lc): mcode = 'TRUNC'
            else:
                extra = lc[cur]; cur += 1
                if extra == 255:
                    extra = struct.unpack_from('<I', bytes(lc[cur:cur+4]))[0]; cur += 4
                mcode = lim + extra
        mlen = mcode + 2 if isinstance(mcode, int) else 'TRUNC'
        if new_dist:
            s = dsyms[dc] if dc < len(dsyms) else None; dc += 1
            if s is None: dinfo = 'TRUNC'
            else:
                sb = (s >> 3) & 31; lo = s & 7
                vmin, vmax = 8 << sb, 16 << sb
                dinfo = f'sym=0x{s:02x} sb={sb} low3={lo} d+7 in [{vmin},{vmax}) &7=={lo}'
            dinfo = 'NEW ' + dinfo
        else:
            dinfo = f'REP{rep}'
        out.append((ti, f'0x{t:02x}', lrun, dinfo, mlen))
    print(f'lenbytes consumed {cur}/{len(lc)}; distsyms consumed {dc}/{len(dsyms)}')
    for ti, th, lr, di, ml in out:
        print(f'tok{ti} {th}: lit_run={lr} {di} match_len={ml}')

if __name__ == '__main__':
    tok = bytes.fromhex(sys.argv[1]) if len(sys.argv) > 1 else b''
    lb = bytes.fromhex(sys.argv[2]) if len(sys.argv) > 2 else b''
    ds = bytes.fromhex(sys.argv[3]) if len(sys.argv) > 3 else b''
    parse(tok, lb, ds)
