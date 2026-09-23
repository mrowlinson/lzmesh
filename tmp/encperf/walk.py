#!/usr/bin/env python3
"""walk.py — block walk + footer parse (S2 container, from allowed spec windows).
Usage: walk.py <encoded.bin>  -> prints blocks, returns 0 if walk exact.
"""
import struct, sys

def walk(data: bytes):
    pos = 0
    n = len(data)
    blocks = []
    while True:
        if pos >= n:
            return blocks, False, "ran out, no FF"
        tag = data[pos]
        if tag == 0xFF:
            if pos != n - 1:
                return blocks, False, f"FF at {pos} but len {n} (trailing)"
            return blocks, True, "ok"
        elif tag == 0x00:
            if pos + 5 > n:
                return blocks, False, "trunc raw hdr"
            ds = struct.unpack_from("<I", data, pos + 1)[0]
            blocks.append({"tag": 0, "pos": pos, "ds": ds, "blen": 5 + ds})
            pos += 5 + ds
        elif tag == 0x01:
            if pos + 9 > n:
                return blocks, False, "trunc comp hdr"
            ds = struct.unpack_from("<I", data, pos + 1)[0]
            bo = struct.unpack_from("<H", data, pos + 5)[0]
            fo = struct.unpack_from("<H", data, pos + 7)[0]
            blen = fo + 10
            info = {"tag": 1, "pos": pos, "ds": ds, "bo": bo, "fo": fo, "blen": blen}
            # footer if present
            if pos + fo + 10 <= n:
                flags, tc, lc, litc, dc = struct.unpack_from("<HHHHH", data, pos + fo)
                info.update({"flags": flags, "tok": tc, "lenc": lc, "litc": litc, "distc": dc,
                             "m_lit": flags & 7, "m_tok": (flags >> 3) & 7,
                             "m_len": (flags >> 6) & 7, "m_dis": (flags >> 9) & 7,
                             "hi": (flags >> 12) & 15})
            blocks.append(info)
            pos += blen
        else:
            return blocks, False, f"bad tag {tag:#x} at {pos}"

def main():
    p = sys.argv[1]
    data = open(p, "rb").read()
    blocks, ok, msg = walk(data)
    print(f"file={p} len={len(data)} blocks={len(blocks)} ok={ok} msg={msg}")
    sds = 0
    for b in blocks:
        if b["tag"] == 0:
            print(f"  RAW pos={b['pos']} ds={b['ds']} blen={b['blen']}")
            sds += b["ds"]
        else:
            f = b.get("flags", -1)
            if f is None or f == -1:
                print(f"  COMP pos={b['pos']} ds={b['ds']} bo={b['bo']} fo={b['fo']} blen={b['blen']} NOFOOT")
            else:
                print(f"  COMP pos={b['pos']} ds={b['ds']} bo={b['bo']} fo={b['fo']} blen={b['blen']} flags={b['flags']:04x}(L{b['m_lit']}T{b['m_tok']}N{b['m_len']}D{b['m_dis']}hi{b['hi']}) tok={b['tok']} len={b['lenc']} lit={b['litc']} dis={b['distc']}")
            sds += b["ds"]
    print(f"sum_ds={sds}")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
