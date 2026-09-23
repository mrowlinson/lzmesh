#!/usr/bin/env python3
# foot.py — footer dump per COMP block. Usage: foot.py <encfile>
import struct, sys
b = open(sys.argv[1], 'rb').read()
n = len(b)
pos, bi = 0, 0
NAMES = {0: 'RAW', 1: 'REPEAT', 2: 'HUFFMAN'}
while pos < n:
    tag = b[pos]
    if tag == 0xFF:
        print(f'END @{pos}')
        break
    if tag == 0x00:
        ds = struct.unpack_from('<I', b, pos + 1)[0]
        print(f'b{bi} raw @{pos} ds={ds}')
        pos += 5 + ds
    elif tag == 0x01:
        ds = struct.unpack_from('<I', b, pos + 1)[0]
        bo = struct.unpack_from('<H', b, pos + 5)[0]
        fo = struct.unpack_from('<H', b, pos + 7)[0]
        fp = pos + fo
        if fp + 10 > n:
            print(f'b{bi} comp @{pos} ds={ds} bo={bo} fo={fo} FOOTER-TRUNC')
            break
        fl, tc, lc, lic, dc = struct.unpack_from('<HHHHH', b, fp)
        m = [(fl >> (3 * i)) & 7 for i in range(4)]
        mn = [NAMES.get(v, f'R{v}') for v in m]
        print(f'b{bi} comp @{pos} ds={ds} bo={bo} fo={fo} flags={fl:#06x} modes={mn} tok={tc} len={lc} lit={lic} dist={dc} rsv={fl>>12:#x}')
        pos += fo + 10
    else:
        print(f'BADTAG {tag:#x} @{pos}')
        break
    bi += 1
    if bi > 200:
        print('... (cap 200)'); break
