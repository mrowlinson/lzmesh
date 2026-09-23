#!/usr/bin/env python3
"""walk5.py — own block walker + footer parser from 02 S2.8/S2.5/S2.3. Bound loops."""
import os, struct, sys

def walk(enc):
    """Return (blocks, clean, err). blocks=[(tag,decoded_size,total_len,bit_off,foot_off)]."""
    pos = 0
    n = len(enc)
    blocks = []
    steps = 0
    while True:
        steps += 1
        if steps > 10000:
            return blocks, False, "too many blocks"
        if pos >= n:
            return blocks, False, "missing END"
        tag = enc[pos]
        if tag == 0xFF:
            if pos != n - 1:
                return blocks, False, f"END not final pos={pos} n={n}"
            return blocks, True, ""
        elif tag == 0x00:
            if pos + 5 > n:
                return blocks, False, "trunc raw hdr"
            (ds,) = struct.unpack_from("<I", enc, pos + 1)
            if ds == 0:
                return blocks, False, "raw ds=0"
            tot = 5 + ds
            if pos + tot > n:
                return blocks, False, "trunc raw body"
            blocks.append(("raw", ds, tot, None, None))
            pos += tot
        elif tag == 0x01:
            if pos + 9 > n:
                return blocks, False, "trunc comp hdr"
            (ds,) = struct.unpack_from("<I", enc, pos + 1)
            (bit_off,) = struct.unpack_from("<H", enc, pos + 5)
            (foot_off,) = struct.unpack_from("<H", enc, pos + 7)
            if ds == 0:
                return blocks, False, "comp ds=0"
            if bit_off < 9 or bit_off > foot_off:
                return blocks, False, f"bad offsets {bit_off}>{foot_off}"
            tot = foot_off + 10
            if pos + tot > n:
                return blocks, False, "trunc comp body"
            blocks.append(("comp", ds, tot, bit_off, foot_off))
            pos += tot
        else:
            return blocks, False, f"bad tag {tag:#x} at {pos}"

def parse_footer(enc, blk_start, foot_off):
    base = blk_start + foot_off
    if base + 10 > len(enc):
        return None, "footer OOB"
    flags, tc, lc, litc, dc = struct.unpack_from("<HHHHH", enc, base)
    modes = [(flags >> (3*i)) & 7 for i in range(4)]
    return {"flags": flags, "modes": modes, "tc": tc, "lc": lc,
            "litc": litc, "dc": dc}, ""

def main():
    d = os.path.dirname(os.path.abspath(__file__))
    mani = os.path.join(d, "manifest_24.txt")
    encdir = os.path.join(d, "enc")
    rows = []
    with open(mani) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            name, ln, sel = line.split()
            encp = os.path.join(encdir, name + ".lzmesh")
            if not os.path.exists(encp):
                rows.append((name, "MISSING ENC", "", "", ""))
                continue
            enc = open(encp, "rb").read()
            blocks, clean, err = walk(enc)
            if not clean:
                rows.append((name, f"WALK-FAIL {err}", "", "", ""))
                continue
            # sum decoded sizes
            tot_ds = sum(b[1] for b in blocks)
            # footer sums for comp blocks
            pos = 0
            tcs = []
            fouts = []
            for (typ, ds, tot, bit_off, foot_off) in blocks:
                if typ == "comp":
                    f, ferr = parse_footer(enc, pos, foot_off)
                    if f is None:
                        fouts.append(f"FOOT-FAIL {ferr}")
                    else:
                        tcs.append(f["tc"])
                        fouts.append(f"tc={f['tc']} lc={f['lc']} litc={f['litc']} dc={f['dc']} flags={f['flags']:#x}")
                pos += tot
            blkdesc = f"{len(blocks)}blk(ds={tot_ds})"
            rows.append((name, f"CLEAN {blkdesc}", f"tottc={sum(tcs)}", ";".join(fouts), f"enc={len(enc)}"))
    for r in rows:
        print(" | ".join(r))

if __name__ == "__main__":
    main()
