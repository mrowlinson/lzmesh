#!/usr/bin/env python3
"""walk2.py — own LZMESH container walk from S2 grammar (allowed 02 window lines 100-292).
Usage: walk2.py <encoded.bin> [--brief]
Prints: nb, total_ds, term_ok, per-block lines:
  R ds=<n> bl=<n> | C ds=<n> bl=<n> bo=<n> fo=<n> flags=<4hex> modes=<l>/<t>/<n>/<d> tok=<n> len=<n> lit=<n> dis=<n>
Modes: 0=RAW 1=REPEAT 2=HUFFMAN else Rsv<n>.
Exit 0 walk ok (terminator lands on final byte, no trailing); 1 = malformed.
"""
import struct, sys

def walk(b):
    pos, blocks, n = 0, [], len(b)
    while True:
        if pos >= n:
            return blocks, False, "ran-out"
        tag = b[pos]
        if tag == 0xFF:
            ok = (pos == n - 1)
            return blocks, ok, "ok" if ok else "trailing-after-FF"
        elif tag == 0x00:
            if pos + 5 > n: return blocks, False, "trunc-raw-hdr"
            ds = struct.unpack_from('<I', b, pos + 1)[0]
            blocks.append(("R", pos, 5 + ds, ds, None, None, None))
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n: return blocks, False, "trunc-comp-hdr"
            ds = struct.unpack_from('<I', b, pos + 1)[0]
            bo = struct.unpack_from('<H', b, pos + 5)[0]
            fo = struct.unpack_from('<H', b, pos + 7)[0]
            bl = fo + 10
            if pos + bl > n: return blocks, False, "trunc-comp-body"
            flags, tok, lenc, litc, disc = struct.unpack_from('<HHHHH', b, pos + fo)
            blocks.append(("C", pos, bl, ds, bo, fo,
                           (flags, tok, lenc, litc, disc)))
            pos += bl
        else:
            return blocks, False, f"badtag-{tag:02x}-at-{pos}"

def fmt_block(b):
    if b[0] == "R":
        _, pos, bl, ds, *_ = b
        return f"R@{pos} ds={ds} bl={bl}"
    _, pos, bl, ds, bo, fo, f = b
    flags, tok, lenc, litc, disc = f
    m = [(flags >> s) & 7 for s in (0, 3, 6, 9)]
    mn = lambda v: "RAW" if v == 0 else ("REP" if v == 1 else ("HUF" if v == 2 else f"R{v}"))
    return (f"C@{pos} ds={ds} bl={bl} bo={bo} fo={fo} flags={flags:04x} "
            f"modes={'/'.join(mn(v) for v in m)} tok={tok} len={lenc} lit={litc} dis={disc}")

def main():
    brief = "--brief" in sys.argv
    paths = [a for a in sys.argv[1:] if not a.startswith("--")]
    rc = 0
    for p in paths:
        b = open(p, "rb").read()
        blocks, ok, why = walk(b)
        tds = sum(x[3] for x in blocks)
        if brief:
            shapes = " + ".join(fmt_block(x) for x in blocks) if blocks else "-"
            print(f"{p} nb={len(blocks)} tds={tds} out={len(b)} term={why} :: {shapes}")
        else:
            print(f"== {p} ({len(b)}B) nb={len(blocks)} tds={tds} term={why}")
            for x in blocks:
                print(f"  {fmt_block(x)}")
        if not ok:
            rc = 1
    return rc

if __name__ == "__main__":
    sys.exit(main())
