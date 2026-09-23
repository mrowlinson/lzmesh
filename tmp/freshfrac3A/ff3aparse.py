#!/usr/bin/env python3
"""ff3aparse: minimal S2 walk + footer dump (from 02 S2.2/S2.3/S2.5/S2.8). No Huffman."""
import struct, sys

def parse(buf):
    pos, blocks = 0, []
    n = len(buf)
    while True:
        if pos >= n: return blocks, "TRUNC"
        tag = buf[pos]
        if tag == 0xFF:
            return blocks, ("OK-EXACT" if pos == n - 1 else f"OK-TRAIL@{pos}")
        if tag == 0x00:
            if pos + 5 > n: return blocks, "TRUNC-RAW"
            ds = struct.unpack_from("<I", buf, pos + 1)[0]
            blocks.append(("raw", ds))
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n: return blocks, "TRUNC-COMP"
            ds = struct.unpack_from("<I", buf, pos + 1)[0]
            bso = struct.unpack_from("<H", buf, pos + 5)[0]
            ffo = struct.unpack_from("<H", buf, pos + 7)[0]
            if pos + ffo + 10 > n: return blocks, "TRUNC-FOOTER"
            flags, tc, lc, litc, dc = struct.unpack_from("<HHHHH", buf, pos + ffo)
            modes = [(flags >> (3 * i)) & 7 for i in range(4)]
            blocks.append(("comp", ds, bso, ffo, flags, tc, lc, litc, dc, modes))
            pos += ffo + 10
        else:
            return blocks, f"BADTAG@{pos}={tag:#x}"

if __name__ == "__main__":
    for path in sys.argv[1:]:
        buf = open(path, "rb").read()
        blocks, status = parse(buf)
        print(f"{path}: len={len(buf)} status={status} nblocks={len(blocks)}")
        for b in blocks:
            if b[0] == "raw":
                print(f"  raw ds={b[1]}")
            else:
                _, ds, bso, ffo, fl, tc, lc, litc, dc, modes = b
                print(f"  comp ds={ds} bso={bso} ffo={ffo} flags={fl:#06x} "
                      f"tok={tc} len={lc} lit={litc} dist={dc} modes={modes}")
