#!/usr/bin/env python3
"""walk.py own — S2.8 block walk. usage: walk.py <encfile> <orig_len>"""
import struct, sys
def walk(path, orig_len):
    b = open(path, 'rb').read()
    n = len(b)
    pos = 0
    total = 0
    nb = 0
    while True:
        if pos >= n:
            return (False, f"oob pos={pos} n={n}", total, nb)
        tag = b[pos]
        if tag == 0xFF:
            ok = (pos == n - 1) and (total == orig_len)
            return (ok, f"end pos={pos} n={n} total={total} orig={orig_len}", total, nb)
        elif tag == 0x00:
            if pos + 5 > n: return (False, "trunc raw hdr", total, nb)
            (rs,) = struct.unpack_from('<I', b, pos+1)
            if rs == 0: return (False, "raw zero", total, nb)
            pos += 5 + rs
            total += rs
            nb += 1
        elif tag == 0x01:
            if pos + 9 > n: return (False, "trunc comp hdr", total, nb)
            (ds,) = struct.unpack_from('<I', b, pos+1)
            (bo,) = struct.unpack_from('<H', b, pos+5)
            (fo,) = struct.unpack_from('<H', b, pos+7)
            if ds == 0: return (False, "comp ds zero", total, nb)
            pos += fo + 10
            total += ds
            nb += 1
        else:
            return (False, f"badtag {tag:#x} at {pos}", total, nb)
if __name__ == "__main__":
    p = sys.argv[1]
    ol = int(sys.argv[2])
    ok, msg, total, nb = walk(p, ol)
    print(f"{'CLEAN' if ok else 'DIRTY'} {msg} blocks={nb}")
    sys.exit(0 if ok else 1)
