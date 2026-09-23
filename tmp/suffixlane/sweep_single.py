#!/usr/bin/env python3
"""Single-distance sweep v2: fixed crafter (B=max(d,128), periodic tail period d).
Checks: symbol byte, lane0 value == suffix + zero pad, lane geometry, index self-consistency.
"""
import random
import subprocess
import sys

D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/suffixlane"
sys.path.insert(0, D)
from parse import walk_stream, parse_footer, parse_lanes, byte_region_split, u16

L = 64


def craft(d, seed=999):
    B = max(d, 128)
    rng = random.Random(seed + d * 7919)
    base = bytearray(rng.randbytes(B))
    inp = bytearray(base)
    for i in range(L):
        inp.append(inp[B - d + i])  # periodic extension, period d (overlap ok)
    return bytes(inp)


def encode(data, tag):
    inp = f"{D}/sd2_in_{tag}.bin"
    outp = f"{D}/sd2_out_{tag}.lzmesh"
    open(inp, "wb").write(data)
    r = subprocess.run([f"{D}/suffix_probe", inp, outp], capture_output=True, text=True)
    return open(outp, "rb").read(), r.stdout.strip()


def expected(d):
    v = d + 7
    sb = v.bit_length() - 1 - 3
    low3 = v & 7
    suffix = (v >> 3) & ((1 << sb) - 1) if sb > 0 else 0
    return sb, low3, suffix


def lane_bytes_of(enc, blk, Ln, lane):
    base = blk["pos"] + blk["bso"]
    s = Ln["lane_starts"][lane]
    ln = Ln["lane_lens"][lane]
    return enc[base + s: base + s + ln]


def check(d):
    data = craft(d)
    enc, line = encode(data, d)
    ok_enc = "match=1" in line
    sb, low3, suffix = expected(d)
    sym = (sb << 3) | low3
    blocks, end = walk_stream(enc)
    declen = sum(x["decoded"] for x in blocks)
    walk_ok = (end == len(enc) - 1) and (declen == len(data))
    # find target blocks with distance_count>0
    tgts = []
    for i, blk in enumerate(blocks):
        if blk["kind"] == "comp":
            f = parse_footer(enc, blk)
            if f["distance_count"] > 0:
                tgts.append((i, blk, f))
    res = {"d": d, "enc_ok": ok_enc, "walk_ok": walk_ok, "nblocks": len(blocks),
           "ntgt": len(tgts), "sb": sb, "low3": low3, "suffix": suffix, "sym": sym}
    if len(tgts) != 1:
        res["verdict"] = f"AMBIG ntgt={len(tgts)}"
        return res
    i, blk, f = tgts[0]
    res.update({"blk": i, "tok": f["token_count"], "dc": f["distance_count"],
                "modes": (f["mode_lit"], f["mode_tok"], f["mode_len"], f["mode_dist"])})
    br = byte_region_split(enc, blk, f)
    dv = br["dist"]
    Ln = parse_lanes(enc, blk)
    if dv is not None and len(dv) == 1 and f["distance_count"] == 1:
        res["sym_obs"] = dv[0]
        res["sym_match"] = (dv[0] == sym)
    else:
        res["sym_obs"] = dv.hex() if dv is not None else "HUFFMAN"
        res["sym_match"] = "?"
    if Ln.get("empty"):
        res["lanes"] = "EMPTY"
        res["lane_pred_ok"] = (sb == 0)
    elif "error" in Ln:
        res["lanes"] = f"ERR {Ln}"
        res["lane_pred_ok"] = False
    else:
        lens = Ln["lane_lens"]
        # prediction under H1 (suffix0->lane0 only, no other lane content):
        # need: no HUFFMAN substream in this block
        nosym = all(m != 2 for m in res["modes"])
        import math
        pred0 = (sb + 7) // 8 if sb > 0 else 0
        pred = [pred0, 0, 0, 0, 0, 0, 0, 0]
        res["lanes"] = f"ib={Ln['index_bits']} pay={Ln['payload_size']} lens={lens}"
        res["nosym"] = nosym
        res["lane_pred_ok"] = (nosym and lens == pred)
        if nosym and sb > 0:
            lb0 = lane_bytes_of(enc, blk, Ln, 0)
            # Story1 (M3-proven): full (v>>3) truncated to flushed bytes
            full = (d + 7) >> 3
            exp = (full & ((1 << (8 * pred0)) - 1)).to_bytes(pred0, "little")
            res["lane0_obs"] = lb0.hex()
            res["lane0_exp"] = exp.hex()
            res["lane0_val_ok"] = (lb0 == exp)
            # reconstruct distance from observed
            s_obs = int.from_bytes(lb0, "little") & ((1 << sb) - 1)
            d_rec = (8 << sb) + low3 + 8 * s_obs - 7
            res["d_recon"] = d_rec
            res["d_recon_ok"] = (d_rec == d)
        elif nosym and sb == 0:
            res["lane0_val_ok"] = Ln.get("empty", False) or lens == [0]*8
    fails = [k for k in ("sym_match", "lane_pred_ok", "lane0_val_ok", "d_recon_ok")
             if k in res and res[k] is False]
    res["verdict"] = "PASS" if (not fails and res.get("sym_match") in (True,)) else (
        "CHECK" if not fails else f"FAIL {fails}")
    return res


if __name__ == "__main__":
    # boundaries d = 2^k - 7, and neighbors
    ds = []
    for k in range(3, 15):
        b = (1 << k) - 7
        for dd in (b - 1, b, b + 1):
            if dd >= 1:
                ds.append(dd)
    ds += [1, 2, 3, 50000, 100000, 500000, 1000000, 4000000, 16000000]
    if len(sys.argv) > 1:
        ds = [int(x) for x in sys.argv[1:]]
    npass = nfail = 0
    for d in ds:
        r = check(d)
        print(f"d={d:>8} sb={r['sb']:>2} sym=0x{r['sym']:02x} enc={r['enc_ok']} walk={r['walk_ok']} "
              f"nb={r['nblocks']} ntgt={r['ntgt']} "
              f"blk={r.get('blk','-')} tok={r.get('tok','-')} dc={r.get('dc','-')} modes={r.get('modes','-')} "
              f"symobs={r.get('sym_obs','-')} symok={r.get('sym_match','-')} "
              f"{r.get('lanes','-')} nosym={r.get('nosym','-')} laneok={r.get('lane_pred_ok','-')} "
              f"l0={r.get('lane0_obs','-')}/{r.get('lane0_exp','-')} l0ok={r.get('lane0_val_ok','-')} "
              f"drec={r.get('d_recon','-')} {r['verdict']}")
        if r["verdict"] == "PASS":
            npass += 1
        else:
            nfail += 1
    print(f"PASS={npass} NONPASS={nfail}")
