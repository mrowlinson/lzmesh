#!/usr/bin/env python3
"""Craft inputs with a single planted match at known distance d.
Layout: base = seeded-random d bytes; tail = base[0:64].
Planted match: pos=d, len=64, dist=d (source 0 avoids backward extension).
L=64 > 39 so lazy parser takes immediately (S5.8 rule 3, hypothesis).
"""
import random
import subprocess
import sys

sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/suffixlane")
from parse import walk_stream, parse_footer, parse_lanes, byte_region_split

L = 64


def craft(d, seed=1234):
    rng = random.Random(seed + d)
    base = rng.randbytes(d)
    tail = base[:L]
    return base + tail


def encode(data, tag):
    d = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/suffixlane"
    inp = f"{d}/sd_in_{tag}.bin"
    outp = f"{d}/sd_out_{tag}.lzmesh"
    open(inp, "wb").write(data)
    r = subprocess.run([f"{d}/suffix_probe", inp, outp], capture_output=True, text=True)
    print(r.stdout.strip(), f"tag={tag}")
    return open(outp, "rb").read()


def expected(d):
    import math
    v = d + 7
    sb = v.bit_length() - 1 - 3
    low3 = v & 7
    suffix = (v >> 3) & ((1 << sb) - 1) if sb > 0 else 0
    return sb, low3, suffix


if __name__ == "__main__":
    ds = [int(x) for x in sys.argv[1:]] or [2, 8, 9, 16, 100, 1000, 5000]
    for d in ds:
        data = craft(d)
        enc = encode(data, d)
        sb, low3, suffix = expected(d)
        print(f"  d={d} expect sb={sb} low3={low3} suffix=0x{suffix:x} sym=0x{(sb<<3)|low3:02x}")
        blocks, end = walk_stream(enc)
        print(f"  blocks={len(blocks)} end={end} enclen={len(enc)} declen={sum(x['decoded'] for x in blocks)} inlen={len(data)}")
        for i, blk in enumerate(blocks):
            if blk["kind"] == "raw":
                print(f"    [{i}] raw decoded={blk['decoded']}")
                continue
            f = parse_footer(enc, blk)
            br = byte_region_split(enc, blk, f)
            Ln = parse_lanes(enc, blk)
            laneinfo = "EMPTY" if Ln.get("empty") else (
                f"ib={Ln.get('index_bits')} isz={Ln.get('index_size')} pay={Ln.get('payload_size')} "
                f"lens={Ln.get('lane_lens')} err={Ln.get('error')}") if "error" not in Ln else f"ERR {Ln}"
            print(f"    [{i}] comp dec={blk['decoded']} bso={blk['bso']} fo={blk['fo']} "
                  f"modes={f['mode_lit']}/{f['mode_tok']}/{f['mode_len']}/{f['mode_dist']} "
                  f"tok={f['token_count']} len={f['length_count']} lit={f['literal_count']} dc={f['distance_count']}")
            dv = br["dist"]
            print(f"        dist_bytes={dv.hex(' ') if dv is not None else 'HUFFMAN'} "
                  f"brlen={br['_byte_region_len']} leftover={br['_leftover']}")
            print(f"        lanes: {laneinfo}")
