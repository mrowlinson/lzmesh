#!/usr/bin/env python3
"""frame_walk.py — own framing walk verification (no trust in spec).
Hypothesized container (to be verified):
  tag 0x00 raw: 1 + u32le decoded_size + payload; total 5+decoded_size
  tag 0x01 compressed: 1 + u32le decoded_size + u16le f1 + u16le f2 + ...; total f2+10
  tag 0xFF END; tags 0x02-0xFE invalid.
Checks: walk consumes exactly, sum decoded_size == input len, END on final byte.
Usage: frame_walk.py <encoded_file> <expected_input_len>
"""
import struct, sys

def walk(data, verbose=True):
    pos = 0
    blocks = []
    n = len(data)
    while True:
        if pos >= n:
            return (False, f"ran off end at pos={pos}", blocks)
        tag = data[pos]
        if tag == 0xFF:
            if pos != n - 1:
                return (False, f"END at {pos} but len={n} trailing={n-1-pos}", blocks)
            blocks.append(("END", pos, 1, None))
            return (True, "ok", blocks)
        elif tag == 0x00:
            if pos + 5 > n:
                return (False, f"raw header truncated at {pos}", blocks)
            (ds,) = struct.unpack_from('<I', data, pos+1)
            total = 5 + ds
            if pos + total > n:
                return (False, f"raw block at {pos} ds={ds} exceeds file", blocks)
            blocks.append(("RAW", pos, total, ds))
            pos += total
        elif tag == 0x01:
            if pos + 9 > n:
                return (False, f"compressed header truncated at {pos}", blocks)
            (ds,) = struct.unpack_from('<I', data, pos+1)
            (f1,) = struct.unpack_from('<H', data, pos+5)
            (f2,) = struct.unpack_from('<H', data, pos+7)
            total = f2 + 10
            if pos + total > n:
                return (False, f"comp block at {pos} ds={ds} f1={f1} f2={f2} total={total} exceeds file len={n}", blocks)
            blocks.append(("COMP", pos, total, (ds, f1, f2)))
            pos += total
        else:
            return (False, f"invalid tag 0x{tag:02x} at {pos}", blocks)

def main():
    path = sys.argv[1]
    exp = int(sys.argv[2]) if len(sys.argv) > 2 else None
    data = open(path, 'rb').read()
    ok, msg, blocks = walk(data)
    s = sum(b[3] if b[0]=="RAW" else (b[3][0] if b[0]=="COMP" else 0) for b in blocks)
    print(f"file={path} len={len(data)} ok={ok} msg={msg}")
    for b in blocks:
        print(f"  {b}")
    print(f"  sum_decoded={s} expected={exp} match={s==exp}")
    if not ok:
        sys.exit(1)
    if exp is not None and s != exp:
        print("  SUM MISMATCH")
        sys.exit(1)

if __name__ == "__main__":
    main()
