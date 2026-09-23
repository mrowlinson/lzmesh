#!/usr/bin/env python3
"""divparse2.py — own LZMESH block parser from docs/02 S2/S3 (R2).
Parses stream: tags, headers, footers, counts, modes. Decodes token shorts for RAW/REPEAT token streams.
HUFFMAN token streams: counts only (no lane reader).
Usage: python3 divparse2.py <enc_file>  -> prints blocks + token shorts.
"""
import struct
import sys

def u16(b, o): return struct.unpack_from('<H', b, o)[0]
def u32(b, o): return struct.unpack_from('<I', b, o)[0]

MODE = {0: 'RAW', 1: 'REPEAT', 2: 'HUFFMAN'}

def decode_token_short(t):
    lit_short = (t >> 6) & 3
    new_dist = (t >> 5) & 1
    if new_dist == 0:
        rep_index = (t >> 3) & 3
        len_short = t & 7
        len_limit = 7
    else:
        rep_index = None
        len_short = t & 0x1F
        len_limit = 31
    return lit_short, new_dist, rep_index, len_short, len_limit

def parse_stream(path):
    b = open(path, 'rb').read()
    n = len(b)
    pos = 0
    blk_idx = 0
    out_lines = []
    out_lines.append(f"file={path} len={n}")
    if n == 0:
        out_lines.append("empty (rejected level, no bytes)")
        return "\n".join(out_lines), []
    blocks = []
    while True:
        if pos >= n:
            out_lines.append(f"ERROR truncated at pos {pos} (no END)")
            break
        tag = b[pos]
        if tag == 0xFF:
            if pos != n - 1:
                out_lines.append(f"END at {pos} but trailing {n-1-pos} bytes")
            else:
                out_lines.append(f"END at {pos} OK")
            pos += 1
            break
        elif tag == 0x00:
            if pos + 5 > n:
                out_lines.append(f"ERROR raw header truncated at {pos}")
                break
            dec = u32(b, pos + 1)
            out_lines.append(f"blk{blk_idx} RAW pos={pos} dec={dec} tot={5+dec}")
            blocks.append(('RAW', dec))
            pos += 5 + dec
        elif tag == 0x01:
            if pos + 9 > n:
                out_lines.append(f"ERROR cmp header truncated at {pos}")
                break
            dec = u32(b, pos + 1)
            bit_off = u16(b, pos + 5)
            foot_off = u16(b, pos + 7)
            tot = foot_off + 10
            out_lines.append(f"blk{blk_idx} CMP pos={pos} dec={dec} bit_off={bit_off} foot_off={foot_off} tot={tot}")
            # footer
            fpos = pos + foot_off
            if fpos + 10 > n:
                out_lines.append(f"  ERROR footer OOB fpos={fpos}")
                break
            flags = u16(b, fpos)
            tc = u16(b, fpos + 2)
            lc = u16(b, fpos + 4)
            litc = u16(b, fpos + 6)
            dc = u16(b, fpos + 8)
            m0 = flags & 7
            m1 = (flags >> 3) & 7
            m2 = (flags >> 6) & 7
            m3 = (flags >> 9) & 7
            resv = (flags >> 12) & 0xF
            out_lines.append(f"  flags=0x{flags:04x} modes lit={MODE.get(m0,m0)} tok={MODE.get(m1,m1)} len={MODE.get(m2,m2)} dist={MODE.get(m3,m3)} resv={resv}")
            out_lines.append(f"  counts tc={tc} lc={lc} litc={litc} dc={dc}")
            # byte region cursor for RAW/REPEAT payloads
            byte_start = pos + 9
            byte_end = pos + bit_off
            cur = byte_start
            # substream order 0,1,2,3
            counts = [litc, tc, lc, dc]
            modes = [m0, m1, m2, m3]
            names = ['lit', 'tok', 'len', 'dist']
            # for dist, payload is symbol bytes (suffix in lanes); RAW/REPEAT still from byte region for symbols
            tok_bytes = None
            for si in range(4):
                cnt = counts[si]
                md = modes[si]
                nm = names[si]
                if md == 0:  # RAW
                    need = cnt if si != 3 else cnt  # dist symbols count bytes
                    # dist symbols are 1 byte each in byte region for RAW
                    avail = byte_end - cur
                    out_lines.append(f"  {nm} RAW cnt={cnt} cur_off={cur-pos} avail={avail} need={need}")
                    if si == 1:
                        if cur + need <= byte_end:
                            tok_bytes = b[cur:cur+need]
                        else:
                            out_lines.append(f"    ERROR tok RAW OOB")
                    cur += need
                elif md == 1:  # REPEAT
                    out_lines.append(f"  {nm} REPEAT cnt={cnt} cur_off={cur-pos}")
                    if cnt > 0:
                        if cur >= byte_end:
                            out_lines.append(f"    ERROR {nm} REPEAT OOB")
                        else:
                            if si == 1:
                                tok_bytes = bytes([b[cur]]) * cnt
                            cur += 1
                elif md == 2:
                    out_lines.append(f"  {nm} HUFFMAN cnt={cnt} (lanes, no dump)")
                else:
                    out_lines.append(f"  {nm} RESERVED mode {md}")
            if cur > byte_end:
                out_lines.append(f"  ERROR byte cursor {cur-pos} past bit_off {bit_off}")
            # token shorts
            if tok_bytes is not None:
                out_lines.append(f"  tokens ({len(tok_bytes)}):")
                # cap dump at 40 for brevity, but note total
                lim = min(len(tok_bytes), 40)
                for i in range(lim):
                    t = tok_bytes[i]
                    ls, nd, ri, lsh, limv = decode_token_short(t)
                    esc = "ESC" if (ls == 3 or lsh == limv) else ""
                    if nd == 0:
                        out_lines.append(f"    t{i}={t:02x} lit={ls} new=0 rep={ri} len={lsh}/{limv} {esc}")
                    else:
                        out_lines.append(f"    t{i}={t:02x} lit={ls} new=1 len={lsh}/{limv} {esc}")
                if len(tok_bytes) > 40:
                    out_lines.append(f"    ... +{len(tok_bytes)-40} more")
            else:
                if modes[1] == 2:
                    out_lines.append(f"  tokens HUFFMAN (no short decode)")
            blocks.append(('CMP', dec, bit_off, foot_off, flags, tc, lc, litc, dc))
            pos += tot
        else:
            out_lines.append(f"ERROR bad tag 0x{tag:02x} at {pos}")
            break
        blk_idx += 1
        if blk_idx > 100:
            out_lines.append("ERROR too many blocks")
            break
    return "\n".join(out_lines), blocks

if __name__ == '__main__':
    txt, _ = parse_stream(sys.argv[1])
    print(txt)
