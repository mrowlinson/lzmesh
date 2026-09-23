#!/usr/bin/env python3
"""walk.py — own framing walk per 02 Part A S2 (allowed lines 1-1001).
Parses stream into blocks, extracts RAW/REPEAT substream payloads from byte region.
Usage: walk.py <encoded.bin> [orig_len]
Prints block table + token/length/literal/distance payloads where readable.
"""
import struct, sys

def u16(b, o): return struct.unpack_from('<H', b, o)[0]
def u32(b, o): return struct.unpack_from('<I', b, o)[0]

MODE = {0: 'RAW', 1: 'REPEAT', 2: 'HUFFMAN'}

def parse(path):
    b = open(path, 'rb').read()
    n = len(b)
    pos, blocks = 0, []
    total_raw = 0
    while True:
        if pos >= n:
            print('WALK-FAIL: ran off end'); break
        tag = b[pos]
        if tag == 0xFF:
            blocks.append(('END', pos))
            print(f'END at {pos}, stream_len={n}, trailing={n-pos-1}')
            break
        elif tag == 0x00:
            if pos + 5 > n: print('WALK-FAIL raw hdr'); break
            rs = u32(b, pos+1)
            total_raw += rs
            blocks.append(('raw', pos, rs))
            print(f'RAW blk@{pos}: decoded_size={rs} blen={5+rs}')
            pos += 5 + rs
        elif tag == 0x01:
            if pos + 9 > n: print('WALK-FAIL comp hdr'); break
            ds = u32(b, pos+1); bo = u16(b, pos+5); fo = u16(b, pos+7)
            blen = fo + 10
            total_raw += ds
            fbase = pos + fo
            flags = u16(b, fbase); tc = u16(b, fbase+2); lc = u16(b, fbase+4)
            litc = u16(b, fbase+6); dc = u16(b, fbase+8)
            modes = [(flags >> (3*i)) & 7 for i in range(4)]
            mnames = [MODE.get(m, f'RSV{m}') for m in modes]
            print(f'COMP blk@{pos}: decoded={ds} boff={bo} foff={fo} blen={blen} '
                  f'byteregion={bo-9} bitstream={fo-bo}')
            print(f'  flags=0x{flags:04x} modes(lit,tok,len,dist)={mnames} '
                  f'tok={tc} len={lc} lit={litc} dist={dc} rsv_hi={(flags>>12)&15}')
            # byte-region cursor walk in substream order 0..3
            cur = pos + 9
            end = pos + bo
            counts = [litc, tc, lc, dc]
            names = ['lit', 'tok', 'len', 'dist']
            for i in range(4):
                m, c = modes[i], counts[i]
                if m == 0: need = c
                elif m == 1: need = 1 if c > 0 else 0
                else: need = 0
                seg = b[cur:cur+need] if need else b''
                print(f'  {names[i]}: {mnames[i]} count={c} bytes[{need}]={seg.hex(" ")}')
                cur += need
            print(f'  bytecursor_end={cur-pos} vs boff={bo} {"OK" if cur==end else "MISMATCH"}')
            blocks.append(('comp', pos, ds, bo, fo, flags, tc, lc, litc, dc, modes))
            pos += blen
        else:
            print(f'WALK-FAIL bad tag 0x{tag:02x} at {pos}'); break
    print(f'sum_decoded={total_raw}')
    return blocks

if __name__ == '__main__':
    exp = int(sys.argv[2]) if len(sys.argv) > 2 else None
    blks = parse(sys.argv[1])
    if exp is not None:
        tot = sum(x[2] for x in blks if x[0] in ('raw', 'comp'))
        print(f'EXPECT={exp} MATCH={tot==exp}')
