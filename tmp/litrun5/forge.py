#!/usr/bin/env python3
# litrun5 forge — 2token all-RAW, variable T0/T1 (clean-room, black-box only)
# usage: forge.py --R R --t0 T0_L --t1l T1_L --t1d T1_D --out BIN
import argparse, struct, sys

def encode_extra(extra):
    # decode_len inverse: extra<255 -> 1 byte; >=255 -> ff + u32le(extra)
    if extra < 0:
        raise ValueError("extra<0")
    if extra < 255:
        return struct.pack("B", extra)
    return b"\xff" + struct.pack("<I", extra)

def dist_params(d):
    # S3.11.a inverse
    assert d >= 1
    v = d + 7
    sb = v.bit_length() - 1 - 3  # floor(log2(v))-3
    assert sb >= 0
    low3 = v & 7
    suffix = (v >> 3) & ((1 << sb) - 1) if sb > 0 else 0
    sym = (sb << 3) | low3
    assert 0 <= sym <= 255
    return sb, low3, suffix, sym

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--R", type=int, required=True)
    ap.add_argument("--t0", type=int, default=2)
    ap.add_argument("--t1l", type=int, default=16)
    ap.add_argument("--t1d", type=int, default=8)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    R, T0, T1L, T1D = a.R, a.t0, a.t1l, a.t1d

    # T0: lit0 rep0, match T0
    if T0 < 2:
        print(f"FORGE-FAIL R={R} t0={T0}: min match 2, pad 0/1 uncraftable (S3.9.b)", file=sys.stderr)
        return 2
    mc0 = T0 - 2
    if mc0 < 7:
        t0_tok = mc0  # lit0 new0 rep0 len=mc0
        t0_lb = b""
    else:
        t0_tok = 7
        t0_lb = encode_extra(mc0 - 7)  # L-9
    # T1: lit R (escape if >=3), new dist, match T1L
    if R < 0:
        print(f"FORGE-FAIL R<0", file=sys.stderr)
        return 2
    if R < 3:
        lit_short = R
        t1_litb = b""
    else:
        lit_short = 3
        t1_litb = encode_extra(R - 3)
    mc1 = T1L - 2
    if mc1 < 0:
        print(f"FORGE-FAIL t1l<2", file=sys.stderr)
        return 2
    if mc1 < 31:
        len5 = mc1
        t1_lenb = b""
    else:
        len5 = 31
        t1_lenb = encode_extra(mc1 - 31)
    t1_tok = (lit_short << 6) | (1 << 5) | len5
    assert 0 <= t0_tok <= 255 and 0 <= t1_tok <= 255

    lb = t0_lb + t1_litb + t1_lenb
    litc = R + 1  # first-byte 1 + T0 lit0 + T1 lit R
    tokc = 2
    lenc = len(lb)
    distc = 1
    sb, low3, suffix, dsym = dist_params(T1D)
    # bitstream: empty iff sb==0 else 5 bytes (lane0 1B + index 4B), sb<=8 only
    if sb == 0:
        bitstream = b""
    else:
        if sb > 8:
            print(f"FORGE-FAIL sb={sb}>8 unsupported", file=sys.stderr)
            return 2
        lane0 = struct.pack("B", suffix & 0xFF)
        index = bytes([0x01, 0x00, 0x00, 0x08])  # idxbits1, lane0=1 rest0
        bitstream = lane0 + index
        assert len(bitstream) == 5

    lits = b"\x41" * litc
    toks = struct.pack("BB", t0_tok, t1_tok)
    dists = struct.pack("B", dsym)
    byte_region = lits + toks + lb + dists
    bo = 9 + len(byte_region)
    fo = bo + len(bitstream)
    ds = 1 + T0 + R + T1L
    # u16 checks
    for name, val in [("litc", litc), ("tokc", tokc), ("lenc", lenc), ("distc", distc), ("bo", bo), ("fo", fo)]:
        if not (0 <= val <= 65535):
            print(f"FORGE-FAIL R={R} t0={T0} t1l={T1L} t1d={T1D}: {name}={val} overflow u16 (no bin)", file=sys.stderr)
            return 2
    if not (fo < ds):
        print(f"FORGE-FAIL C6 fo={fo} ds={ds}", file=sys.stderr)
        return 2
    blen = fo + 10
    slen = blen + 1
    # build
    hdr = struct.pack("B", 0x01) + struct.pack("<I", ds) + struct.pack("<H", bo) + struct.pack("<H", fo)
    ftr = struct.pack("<HHHHH", 0x0000, tokc, lenc, litc, distc)
    blob = hdr + byte_region + bitstream + ftr + b"\xff"
    assert len(blob) == slen, f"{len(blob)} vs {slen}"
    # walk verify
    assert blob[0] == 0x01
    assert blob[fo + 10] == 0xFF and fo + 10 == slen - 1
    wds = struct.unpack_from("<I", blob, 1)[0]
    wbo = struct.unpack_from("<H", blob, 5)[0]
    wfo = struct.unpack_from("<H", blob, 7)[0]
    assert (wds, wbo, wfo) == (ds, bo, fo)
    with open(a.out, "wb") as f:
        f.write(blob)
    whdr = blob[0:9].hex()
    wftr = ftr.hex()
    print(f"FORGED R={R} t0={T0} t1l={T1L} t1d={T1D} ds={ds} litc={litc} lenc={lenc} bo={bo} fo={fo} blen={blen} slen={slen} t0tok={t0_tok:02x} t1tok={t1_tok:02x} dsym={dsym:02x} sb={sb} suffix={suffix} lb={lb.hex() or '-'} bin={a.out}")
    print(f"WALK OK pos0 tag01 ds={ds} bo={bo} fo={fo} -> pos{blen} END ff final slen={slen}")
    print(f"WHDR {whdr} WFTR {wftr} WEND ff")
    return 0

if __name__ == "__main__":
    sys.exit(main())
