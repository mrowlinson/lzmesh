#!/usr/bin/env python3
"""Gap craft for large D: base B=4096 random + zeros gap + tail=base[B-64:].
Tail at P=B+G, source S=P-d=B-64 (G=d-64). Distance exactly d, input ~d bytes
but highly compressible (no S5.3-step-4 fallback)."""
import random
import subprocess
import sys

D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/suffixlane"
sys.path.insert(0, D)
from parse import walk_stream, parse_footer, parse_lanes, byte_region_split

B = 4096
L = 64


def craft(d, seed=777):
    assert d > B
    rng = random.Random(seed + d)
    base = bytearray(rng.randbytes(B))
    G = d - 64
    gap = bytearray(G)  # zeros
    assert gap[-1] != base[B - 65], "backward-extend hazard"
    tail = bytes(base[B - 64:])
    return bytes(base) + bytes(gap) + tail


def encode(data, tag):
    inp = f"{D}/gd_in_{tag}.bin"
    outp = f"{D}/gd_out_{tag}.lzmesh"
    open(inp, "wb").write(data)
    r = subprocess.run([f"{D}/suffix_probe", inp, outp], capture_output=True, text=True)
    return open(outp, "rb").read(), r.stdout.strip()


def check(d):
    data = craft(d)
    enc, line = encode(data, d)
    v = d + 7
    sb = v.bit_length() - 1 - 3
    low3 = v & 7
    full = v >> 3
    sym = (sb << 3) | low3
    nbytes = (sb + 7) // 8
    exp = (full & ((1 << (8 * nbytes)) - 1)).to_bytes(nbytes, "little") if nbytes else b""
    blocks, end = walk_stream(enc)
    walk_ok = (end == len(enc) - 1) and sum(x["decoded"] for x in blocks) == len(data)
    tgts = [(i, b) for i, b in enumerate(blocks) if b["kind"] == "comp"
            and parse_footer(enc, b)["distance_count"] > 0]
    s = f"d={d} sb={sb} sym=0x{sym:02x} full=0x{full:x} exp_lane0={exp.hex() or 'empty'} {line.strip()} walk={walk_ok} nb={len(blocks)} ntgt={len(tgts)}"
    if len(tgts) != 1:
        return s + " AMBIG"
    i, blk = tgts[0]
    f = parse_footer(enc, blk)
    br = byte_region_split(enc, blk, f)
    Ln = parse_lanes(enc, blk)
    dv = br["dist"]
    if dv is None:
        return s + f" blk{i} DIST-HUFFMAN dc={f['distance_count']}"
    syms = [dv[0]] * f["distance_count"] if f["mode_dist"] == 1 else list(dv)
    s += f" blk{i} tok={f['token_count']} dc={f['distance_count']} modes={f['mode_lit']}/{f['mode_tok']}/{f['mode_len']}/{f['mode_dist']} syms={[hex(x) for x in syms]}"
    if len(syms) == 1 and syms[0] == sym:
        s += " SYM-OK"
    else:
        return s + " SYM-DIFF"
    nosym = all(m != 2 for m in (f["mode_lit"], f["mode_tok"], f["mode_len"], f["mode_dist"]))
    if Ln.get("empty"):
        return s + f" nosym={nosym} LANES-EMPTY exp_empty={sb == 0}"
    lens = Ln["lane_lens"]
    base = blk["pos"] + blk["bso"]
    l0 = enc[base: base + lens[0]]
    pred_lens = [nbytes] + [0] * 7
    s += f" nosym={nosym} ib={Ln['index_bits']} lens={lens} l0={l0.hex()}"
    s += f" LEN-{'OK' if (nosym and lens == pred_lens) else 'DIFF'} VAL-{'OK' if (nosym and l0 == exp) else 'DIFF'}"
    return s


if __name__ == "__main__":
    for d in [int(x) for x in sys.argv[1:]] or [524281, 600000, 1048569]:
        print(check(d), flush=True)
