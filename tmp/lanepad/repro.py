#!/usr/bin/env python3
"""(a) reproduce bit1=1 pads near 2 known shapes. fresh encodes, record triggers."""
import os, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import enc_bytes, block_walk, parse_comp_block
from flip import fliptest_stream

HERE = os.path.dirname(os.path.abspath(__file__))

def lane0_pad(data):
    enc, _ = enc_bytes(data)
    blocks, tpos, ok = block_walk(enc)
    if not ok:
        return ("WALKFAIL", None, enc)
    recs, meta = fliptest_stream(data, enc)
    for r in recs:
        if r.get("block") == 0 and r.get("lane") == 0 and r.get("len", 0) > 0 and "fbyte_hex" in r:
            return (r, meta, enc)
    return (None, meta, enc)

def main():
    out = open(os.path.join(HERE, "repro.log"), "w")
    # Shape A: tiny single-suffix (period P, size N) -> lane0 len1 fb?? k?
    out.write("## Shape A: period-P x N (expect disc1 ib1 lane0 len1, suffix single-1)\n")
    for P in [8, 9, 15, 16, 17, 25, 32, 64, 100, 256]:
        for N in [1024, 4096]:
            data = bytes(range(P)) * (N // P + 1)
            data = data[:N]
            r, meta, enc = lane0_pad(data)
            if r is None or r == "WALKFAIL":
                out.write("P=%d N=%d: %s enclen=%d\n" % (P, N, r, len(enc)))
                continue
            out.write("P=%d N=%d enclen=%d fb=%s k=%s pad=%s bit1=%s contig=%s\n" % (
                P, N, len(enc), r["fbyte_hex"], r["k"], r["pad_desc"], r["bit1"], r["contig"]))
    # Shape B: text-ish HUFFMAN+suffix lane0 k1 bit1 (vary length + mutation)
    out.write("## Shape B: phrase text length sweep (expect lane0 k1 fb02/03 bit1=1)\n")
    base = b"the quick brown fox jumps over the lazy dog. "
    for N in [2000, 4000, 8000, 12000, 20000]:
        data = (base * ((N // len(base)) + 1))[:N]
        r, meta, enc = lane0_pad(data)
        if r is None or r == "WALKFAIL":
            out.write("N=%d: %s enclen=%d\n" % (N, r, len(enc)))
            continue
        out.write("N=%d enclen=%d fb=%s k=%s pad=%s bit1=%s flags=0x%04x tok=%d dis=%d\n" % (
            N, len(enc), r["fbyte_hex"], r["k"], r["pad_desc"], r["bit1"], r["flags"], r["tokc"], r["disc"]))
    # Shape B2: single-char mutations of 8k text (neighbor determinism)
    out.write("## Shape B2: 8k text +1B mutations (does bit1 track?)\n")
    data0 = (base * 200)[:8000]
    for pos, val in [(0, 0x58), (100, 0x59), (1000, 0x5A), (4000, 0x61), (7999, 0x62)]:
        m = bytearray(data0); m[pos] = val
        r, meta, enc = lane0_pad(bytes(m))
        if r is None or r == "WALKFAIL":
            out.write("mut@%d: %s\n" % (pos, r)); continue
        out.write("mut@%d enclen=%d fb=%s k=%s pad=%s bit1=%s\n" % (
            pos, len(enc), r["fbyte_hex"], r["k"], r["pad_desc"], r["bit1"]))
    out.close()
    print(open(os.path.join(HERE, "repro.log")).read())

if __name__ == "__main__":
    main()
