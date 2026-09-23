#!/usr/bin/env python3
"""walk.py — own block-walk validator per 02 S2.8 (allowed spec excerpt).
usage: walk.py <encoded.bin> <orig_len>
prints: clean=1/0 blocks=N sum_decoded=M term_pos=P total=T
clean iff walk consumes exactly, 0xFF lands on final byte, sum==orig_len.
No other spec used."""
import struct, sys
def walk(b: bytes, orig_len: int):
    pos = 0; n = len(b); blocks = 0; s = 0
    if n == 0: return (False, "empty", blocks, s, -1)
    while True:
        if pos >= n: return (False, "oob", blocks, s, pos)
        tag = b[pos]
        if tag == 0xFF:
            clean = (pos == n-1 and s == orig_len)
            return (clean, "ok" if clean else f"term@{pos} total{n} sum{s} orig{orig_len}", blocks, s, pos)
        elif tag == 0x00:
            if pos+5 > n: return (False, "raw-hdr-trunc", blocks, s, pos)
            (ds,) = struct.unpack_from('<I', b, pos+1)
            if ds == 0: return (False, "raw-ds0", blocks, s, pos)
            pos += 5 + ds; s += ds; blocks += 1
        elif tag == 0x01:
            if pos+9 > n: return (False, "comp-hdr-trunc", blocks, s, pos)
            (ds,) = struct.unpack_from('<I', b, pos+1)
            (fo,) = struct.unpack_from('<H', b, pos+7)
            if ds == 0: return (False, "comp-ds0", blocks, s, pos)
            pos += fo + 10; s += ds; blocks += 1
        else:
            return (False, f"badtag@{pos}={tag:#x}", blocks, s, pos)
        if blocks > 100000: return (False, "too-many", blocks, s, pos)
if __name__ == "__main__":
    enc = open(sys.argv[1], "rb").read()
    orig = int(sys.argv[2])
    ok, msg, nb, s, tp = walk(enc, orig)
    print(f"clean={int(ok)} blocks={nb} sum={s} term={tp} total={len(enc)} msg={msg}")
