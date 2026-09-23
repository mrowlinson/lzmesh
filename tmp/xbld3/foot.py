#!/usr/bin/env python3
"""foot.py — own compressed-block footer dump. usage: foot.py <encfile>
prints per comp block: idx ds b_off f_off flags modes tok len lit dist."""
import struct, sys
def main():
    b = open(sys.argv[1], 'rb').read(); n = len(b); pos = 0; i = 0
    while pos < n:
        t = b[pos]
        if t == 0xFF: break
        if t == 0x00:
            ds = struct.unpack_from('<I', b, pos+1)[0]; pos += 5+ds; continue
        if t != 0x01: print(f'badtag 0x{t:02x} @{pos}'); break
        ds = struct.unpack_from('<I', b, pos+1)[0]
        bo = struct.unpack_from('<H', b, pos+5)[0]
        fo = struct.unpack_from('<H', b, pos+7)[0]
        f = pos+fo
        fl, tok, ln, lit, dst = struct.unpack_from('<HHHHH', b, f)
        modes = [(fl >> (3*k)) & 7 for k in range(4)]
        print(f'blk{i} ds={ds} boff={bo} foff={fo} enclen={fo+10} flags=0x{fl:04x} modes={modes} tok={tok} len={ln} lit={lit} dist={dst}')
        i += 1; pos += fo+10
sys.exit(main())
