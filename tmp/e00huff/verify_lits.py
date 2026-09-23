#!/usr/bin/env python3
"""Verify HUFFMAN/REPEAT/RAW literals decode byte-exact vs input slice, per block.
Usage: verify_lits.py <input> <encoded> ... (pairs). Exit nonzero on mismatch."""
import struct
import sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/e00huff')
from blockparse import u16, u32, LaneReader, parse_huff_substream

def check_pair(in_path, enc_path):
    src = open(in_path, 'rb').read()
    data = open(enc_path, 'rb').read()
    pos = 0; bi = 0; off = 0; fails = 0; huff_n = 0
    while True:
        tag = data[pos]
        if tag == 0xFF: break
        if tag == 0x00:
            D = u32(data, pos+1)
            if data[pos+5:pos+5+D] != src[off:off+D]:
                print(f'{enc_path} blk{bi} RAW MISMATCH'); fails += 1
            off += D; pos += 5+D; bi += 1; continue
        D = u32(data, pos+1); bo = u16(data, pos+5); fo = u16(data, pos+7)
        fpos = pos+fo
        flags = u16(data, fpos); tok = u16(data, fpos+2)
        lenc = u16(data, fpos+4); litc = u16(data, fpos+6); distc = u16(data, fpos+8)
        modes = [(flags >> (3*m)) & 7 for m in range(4)]
        exp = src[off:off+D]
        lits = None
        cur = pos+9
        counts = [litc, tok, lenc, distc]
        for m in range(4):
            md = modes[m]; c = counts[m]
            if m == 0:
                if md == 0: lits = list(data[cur:cur+c]); cur += c
                elif md == 1:
                    lits = [data[cur]] * c if c else []; cur += 1 if c else 0
                else: lits = 'HUFF'
            else:
                if md == 0: cur += c
                elif md == 1: cur += 1 if c else 0
        status = ''
        if lits == 'HUFF':
            huff_n += 1
            region = bytes(data[pos+bo:pos+fo])
            ib = region[-1] >> 3; isz = max(4, (7*ib+12)//8); psz = len(region)-isz
            idx = region[psz:]; lens = []
            for i in range(7):
                bit = i*ib; by = bit//8; sh = bit % 8; v = 0
                for k in range(4):
                    if by+k < len(idx): v |= idx[by+k] << (8*k)
                lens.append((v >> sh) & ((1 << ib)-1) if ib else 0)
            lens.append(psz - sum(lens))
            starts = [0]*8
            for i in range(1, 8): starts[i] = starts[i-1]+lens[i-1]
            payload = region[:psz]
            ov = bytes(data[pos+bo+psz:pos+bo+psz+16])
            lanes = [LaneReader(payload, s*8, ov) for s in starts]
            # decode only literal substream (first in order); others needed only
            # to advance lanes — E00 has no other HUFFMAN substream, so stop here.
            inf = parse_huff_substream('literals', litc, lanes)
            got = bytes(inf['symbols'])
            ok = (got == exp and litc == D)
            status = f'HUFFMAN litc={litc} D={D} exact={ok} metak={inf["meta_kraft10"]} symk={inf["sym_kraft10"]} maxlen={inf["sym_maxlen"]} alpha={len(inf["alphabet"])}'
            if not ok: fails += 1
        else:
            got = bytes(lits)
            ok = (got == exp and litc == D)
            status = f'{"RAW" if modes[0]==0 else "REPEAT"} litc={litc} D={D} exact={ok}' + (f' val=0x{lits[0]:02x}' if modes[0]==1 and lits else '')
            if not ok: fails += 1
        # token/length/dist invariants
        inv = f'tok={tok} len={lenc} dist={distc}'
        print(f'{enc_path} blk{bi} D={D}: {status} | {inv}')
        off += D; pos += fo+10; bi += 1
    print(f'{enc_path}: blocks={bi} huff_blocks={huff_n} input_covered={off}/{len(src)} fails={fails}')
    return fails

if __name__ == '__main__':
    args = sys.argv[1:]
    assert len(args) % 2 == 0
    total = 0
    for i in range(0, len(args), 2):
        total += check_pair(args[i], args[i+1])
    print(f'TOTAL fails={total}')
    sys.exit(1 if total else 0)
