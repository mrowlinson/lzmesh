#!/usr/bin/env python3
"""parse footer YOU parse: walk stream, extract compressed-block footers.
own code, re-derived from Part A container (tag/u32/u16x2/footer10).
usage: parse_footer.py <enc_file>  -> prints blocks + footers
"""
import struct, sys

def parse(path):
    b = open(path, 'rb').read()
    pos = 0
    idx = 0
    out = []
    while pos < len(b):
        tag = b[pos]
        if tag == 0xFF:
            print(f"END at {pos} total_len={len(b)}")
            pos += 1
            break
        elif tag == 0x00:
            if pos + 5 > len(b):
                print("TRUNC raw hdr"); break
            ds = struct.unpack_from('<I', b, pos + 1)[0]
            print(f"block{idx}: RAW pos={pos} decoded_size={ds} blen={5+ds}")
            out.append(('raw', pos, ds))
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > len(b):
                print("TRUNC comp hdr"); break
            ds = struct.unpack_from('<I', b, pos + 1)[0]
            boff = struct.unpack_from('<H', b, pos + 5)[0]
            foff = struct.unpack_from('<H', b, pos + 7)[0]
            blen = foff + 10
            print(f"block{idx}: COMP pos={pos} decoded_size={ds} bitstream_off={boff} footer_off={foff} blen={blen}")
            if pos + foff + 10 > len(b):
                print("  TRUNC footer"); break
            fp = pos + foff
            flags, tc, lc, litc, dc = struct.unpack_from('<HHHHH', b, fp)
            ml = flags & 7; mt = (flags >> 3) & 7; mlen = (flags >> 6) & 7; md = (flags >> 9) & 7; res = (flags >> 12) & 15
            print(f"  footer@{fp}: flags=0x{flags:04x} modes=[{ml},{mt},{mlen},{md}] res={res} token={tc} length={lc} literal={litc} dist={dc}")
            print(f"  byte_region_len={boff-9} bitstream_len={foff-boff}")
            out.append(('comp', pos, ds, boff, foff, flags, tc, lc, litc, dc))
            pos += blen
        else:
            print(f"BADTAG 0x{tag:02x} at {pos}")
            break
        idx += 1
    if pos != len(b):
        print(f"TRAIL pos={pos} len={len(b)}")
    return out

if __name__ == '__main__':
    parse(sys.argv[1])
