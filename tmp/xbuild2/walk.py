#!/usr/bin/env python3
"""Own S2 block walk (container grammar from allowed spec window). No sibling reads."""
import struct, sys

def walk(buf: bytes):
    """Returns (ok, nb, shapes, err). shapes: list of R(ds)/C(ds/bl/flags/tok/len/lit/dis)."""
    pos, n = 0, len(buf)
    shapes = []
    nb = 0
    while True:
        if pos >= n:
            return False, nb, shapes, f"no-end pos={pos} len={n}"
        tag = buf[pos]
        if tag == 0xFF:
            if pos != n - 1:
                return False, nb, shapes, f"trailing pos={pos} len={n}"
            return True, nb, shapes, ""
        elif tag == 0x00:
            if pos + 5 > n:
                return False, nb, shapes, "trunc-raw-hdr"
            (ds,) = struct.unpack_from("<I", buf, pos + 1)
            if ds == 0:
                return False, nb, shapes, "raw-ds0"
            pos += 5 + ds
            shapes.append(f"R{ds}")
            nb += 1
        elif tag == 0x01:
            if pos + 9 > n:
                return False, nb, shapes, "trunc-comp-hdr"
            (ds,) = struct.unpack_from("<I", buf, pos + 1)
            (bo,) = struct.unpack_from("<H", buf, pos + 5)
            (fo,) = struct.unpack_from("<H", buf, pos + 7)
            if ds == 0 or bo < 9 or bo > fo:
                return False, nb, shapes, f"bad-off ds={ds} bo={bo} fo={fo}"
            bl = fo + 10
            if pos + bl > n:
                return False, nb, shapes, "trunc-comp-body"
            fpos = pos + fo
            flags, tok, leng, lit, dis = struct.unpack_from("<HHHHH", buf, fpos)
            shapes.append(f"C{ds}/{bl}/f{flags:04x}/t{tok}n{leng}l{lit}d{dis}")
            pos += bl
            nb += 1
        else:
            return False, nb, shapes, f"badtag {tag:#x} at {pos}"

if __name__ == "__main__":
    for p in sys.argv[1:]:
        b = open(p, "rb").read()
        ok, nb, sh, err = walk(b)
        print(f"{p}: ok={ok} nb={nb} {sh} {err}")
