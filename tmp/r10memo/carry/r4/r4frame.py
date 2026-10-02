#!/usr/bin/env python3
# r4frame.py — LZMESH framing walk (black-box header scan; r4-memo bed).
# RAW=0x00+ds.u32 (len 5+ds); COMP=0x01+ds.u32+bo.u16+fo.u16 (len fo+10).
import struct, sys

for path in sys.argv[1:]:
    b = open(path, "rb").read()
    pos, i, out = 0, 0, []
    ok = True
    while pos < len(b):
        tag = b[pos]
        if tag == 0xFF:
            out.append(f"END@{pos}")
            pos += 1
            break
        if tag == 0x00:
            ds, = struct.unpack_from("<I", b, pos + 1)
            out.append(f"blk{i}:RAW ds={ds} len={5+ds}")
            pos += 5 + ds
        elif tag == 0x01:
            ds, bo, fo = struct.unpack_from("<IHH", b, pos + 1)
            out.append(f"blk{i}:COMP ds={ds} bo={bo} fo={fo} len={fo+10}")
            pos += fo + 10
        else:
            out.append(f"blk{i}:BADTAG@{pos}=0x{tag:02x}")
            ok = False
            break
        i += 1
    trail = len(b) - pos
    print(f"{path}: n={len(b)} blocks={i} consumed={pos} trail={trail} "
          f"{'OK' if ok and trail==0 else 'MISMATCH'}")
    for l in out:
        print(f"  {l}")
