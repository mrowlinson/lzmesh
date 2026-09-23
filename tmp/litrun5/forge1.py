#!/usr/bin/env python3
# litrun5 forge1 — 1token all-RAW supplement (smaller-ds @same R, C6 escape)
# usage: forge1.py --R R --L L --d D --out BIN
import argparse, struct, sys
def encode_extra(e):
    return struct.pack("B", e) if e < 255 else b"\xff" + struct.pack("<I", e)
def dist_params(d):
    v = d + 7; sb = v.bit_length() - 1 - 3; low3 = v & 7
    suffix = (v >> 3) & ((1 << sb) - 1) if sb > 0 else 0
    return sb, low3, suffix, (sb << 3) | low3
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--R", type=int, required=True)
    ap.add_argument("--L", type=int, required=True)
    ap.add_argument("--d", type=int, default=8)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    R, L, D = a.R, a.L, a.d
    if L < 2:
        print("FORGE-FAIL L<2", file=sys.stderr); return 2
    lit_short = R if R < 3 else 3
    litb = b"" if R < 3 else encode_extra(R - 3)
    mc = L - 2
    len5, lenb = (mc, b"") if mc < 31 else (31, encode_extra(mc - 31))
    tok = (lit_short << 6) | 0x20 | len5
    lb = litb + lenb
    litc, tokc, lenc, distc = R + 1, 1, len(lb), 1
    sb, low3, suffix, dsym = dist_params(D)
    bs = b"" if sb == 0 else (struct.pack("B", suffix & 0xFF) + bytes([1, 0, 0, 8]))
    if sb > 8:
        print("FORGE-FAIL sb>8", file=sys.stderr); return 2
    byte_region = b"\x41" * litc + struct.pack("B", tok) + lb + struct.pack("B", dsym)
    bo = 9 + len(byte_region); fo = bo + len(bs); ds = 1 + R + L
    for n, v in [("litc", litc), ("tokc", tokc), ("lenc", lenc), ("distc", distc), ("bo", bo), ("fo", fo)]:
        if not (0 <= v <= 65535):
            print(f"FORGE-FAIL {n}={v} u16", file=sys.stderr); return 2
    if not (fo < ds):
        print(f"FORGE-FAIL C6 fo={fo} ds={ds}", file=sys.stderr); return 2
    blen, slen = fo + 10, fo + 11
    hdr = struct.pack("B", 1) + struct.pack("<I", ds) + struct.pack("<H", bo) + struct.pack("<H", fo)
    ftr = struct.pack("<HHHHH", 0, tokc, lenc, litc, distc)
    blob = hdr + byte_region + bs + ftr + b"\xff"
    assert len(blob) == slen and blob[fo + 10] == 0xFF
    open(a.out, "wb").write(blob)
    print(f"FORGED1 R={R} L={L} d={D} ds={ds} litc={litc} lenc={lenc} bo={bo} fo={fo} tok={tok:02x} dsym={dsym:02x} sb={sb} lb={lb.hex() or '-'} bin={a.out}")
    print(f"WALK OK ds={ds} bo={bo} fo={fo} slen={slen}")
    print(f"WHDR {blob[0:9].hex()} WFTR {ftr.hex()} WEND ff")
    return 0
if __name__ == "__main__":
    import sys; sys.exit(main())
