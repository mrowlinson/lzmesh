#!/usr/bin/env python3
# lanes.py — S3.3 lane geometry per COMP block. Usage: lanes.py <encfile>
import struct, sys
b = open(sys.argv[1], 'rb').read()
n = len(b)
pos, bi = 0, 0
while pos < n:
    tag = b[pos]
    if tag == 0xFF:
        break
    if tag == 0x00:
        ds = struct.unpack_from('<I', b, pos + 1)[0]
        pos += 5 + ds
    elif tag == 0x01:
        ds = struct.unpack_from('<I', b, pos + 1)[0]
        bo = struct.unpack_from('<H', b, pos + 5)[0]
        fo = struct.unpack_from('<H', b, pos + 7)[0]
        rs = fo - bo
        if rs == 0:
            print(f'b{bi} ds={ds} bitstream EMPTY')
        else:
            base = pos + bo
            ib = b[base + rs - 1] >> 3
            if 1 <= ib <= 31:
                isz = max(4, (7 * ib + 12) // 8)
                ps = rs - isz
                lens = []
                for i in range(7):
                    bit = i * ib
                    w = struct.unpack_from('<I', b, base + ps + bit // 8)[0]
                    lens.append((w >> (bit % 8)) & ((1 << ib) - 1))
                lens.append(ps - sum(lens))
                print(f'b{bi} ds={ds} rs={rs} ib={ib} isz={isz} ps={ps} lanes={lens} sumok={sum(lens)==ps}')
            else:
                print(f'b{bi} ds={ds} rs={rs} ib={ib} OUT-OF-RANGE')
        pos += fo + 10
    else:
        break
    bi += 1
    if bi > 60:
        print('... cap'); break
