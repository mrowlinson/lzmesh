#!/usr/bin/env python3
"""walk.py — block walk + footer dump over pal_probe HEX lines.
Usage: walk.py <full.txt>
Parses every HEX line, walks blocks per S2.8, prints per-corpus walk + footers.
"""
import sys

def u32(b, o): return b[o] | (b[o+1]<<8) | (b[o+2]<<16) | (b[o+3]<<24)
def u16(b, o): return b[o] | (b[o+1]<<8)

def walk(name, enc, in_len):
    pos = 0; blocks = []; total = 0; err = None
    n = len(enc)
    while True:
        if pos >= n:
            err = f"ran out at pos={pos}"; break
        tag = enc[pos]
        if tag == 0xFF:
            if pos != n - 1:
                err = f"END at {pos} but len={n} (trailing {n-1-pos})"
            pos += 1
            break
        elif tag == 0x00:
            if pos + 5 > n: err = "trunc raw hdr"; break
            rs = u32(enc, pos+1)
            blocks.append(("raw", pos, rs, None, None, None))
            total += rs; pos += 5 + rs
        elif tag == 0x01:
            if pos + 9 > n: err = "trunc comp hdr"; break
            rs = u32(enc, pos+1); bo = u16(enc, pos+5); fo = u16(enc, pos+7)
            if fo + 10 > n - pos:
                err = f"footer overrun fo={fo} pos={pos} len={n}"; break
            fbase = pos + fo
            flags = u16(enc, fbase); tc = u16(enc, fbase+2)
            lc = u16(enc, fbase+4); litc = u16(enc, fbase+6); dc = u16(enc, fbase+8)
            blocks.append(("comp", pos, rs, bo, fo,
                           (flags, tc, lc, litc, dc)))
            total += rs; pos += fo + 10
        else:
            err = f"bad tag 0x{tag:02x} at {pos}"; break
    ok = (err is None and total == in_len and pos == n)
    return blocks, total, err, ok

def main(path):
    corpus_size = {}
    hexes = {}
    for line in open(path):
        line = line.rstrip("\n")
        if line.startswith("CORPUS "):
            parts = dict(p.split("=", 1) for p in line.split()[1:])
            corpus_size[parts["name"]] = (int(parts["in"]), int(parts["enc"]))
        elif line.startswith("HEX "):
            _, nm, hx = line.split(" ", 2)
            hexes[nm.split("=",1)[1]] = bytes.fromhex(hx)
    n_ok = 0; n_all = 0
    for cname, (in_len, enc_len) in sorted(corpus_size.items()):
        if cname not in hexes:
            print(f"{cname}: NO-HEX enc={enc_len} SKIP")
            continue
        enc = hexes[cname]
        assert len(enc) == enc_len, (cname, len(enc), enc_len)
        blocks, total, err, ok = walk(cname, enc, in_len)
        n_all += 1; n_ok += ok
        nraw = sum(1 for b in blocks if b[0]=="raw")
        ncomp = sum(1 for b in blocks if b[0]=="comp")
        print(f"{cname}: in={in_len} enc={enc_len} blocks={len(blocks)} "
              f"(raw={nraw} comp={ncomp}) sum={total} ok={ok}"
              + (f" ERR={err}" if err else "")
              + ("" if total==in_len else f" SUM-MISMATCH"))
        for i, b in enumerate(blocks):
            if b[0]=="raw":
                print(f"    blk{i}: raw off={b[1]} rs={b[2]}")
            else:
                f = b[5]
                print(f"    blk{i}: comp off={b[1]} rs={b[2]} bo={b[3]} fo={b[4]} "
                      f"flags=0x{f[0]:04x} tok={f[1]} len={f[2]} lit={f[3]} dist={f[4]}")
    print(f"WALK-EXACT {n_ok}/{n_all}")

if __name__ == "__main__":
    main(sys.argv[1])
