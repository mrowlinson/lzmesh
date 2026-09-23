#!/usr/bin/env python3
"""Framing + lane-index evidence collector. Pairs *_in_*.bin with *_out_*.lzmesh
plus fresh variety corpus. Verifies walk, constraints, index self-consistency,
encoder-choice ib, ib uniqueness (brute force), byte-region accounting."""
import glob
import math
import os
import random
import subprocess
import sys

D = "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/suffixlane"
sys.path.insert(0, D)
from parse import walk_stream, parse_footer, parse_lanes, byte_region_split, u16


def gen_variety():
    rng = random.Random(42)
    corp = {}
    corp["zeros1k"] = b"\x00" * 1000
    corp["zeros64k"] = b"\x00" * 65536
    corp["rand1k"] = rng.randbytes(1000)
    corp["rand60k"] = rng.randbytes(60000)
    corp["text20k"] = (b"The quick brown fox jumps over the lazy dog. " * 450)[:20000]
    corp["text200k"] = (b"LZMESH combines LZ77 with length-limited Huffman coding. " * 4000)[:200000]
    corp["alpha4"] = bytes(rng.choice(b"ACGT") for _ in range(30000))
    corp["mixed"] = rng.randbytes(5000) + b"B" * 5000 + rng.randbytes(5000)
    for name, data in corp.items():
        inp = f"{D}/v_in_{name}.bin"
        outp = f"{D}/v_out_{name}.lzmesh"
        open(inp, "wb").write(data)
        subprocess.run([f"{D}/suffix_probe", inp, outp], capture_output=True, text=True)
    return [f"{D}/v_out_{n}.lzmesh" for n in corp]


def ib_bruteforce(region):
    """For each ib 1..23: decode lens, report validity signals."""
    rsz = len(region)
    out = {}
    for ib in range(1, 24):
        isz = max(4, (7 * ib + 12) // 8)
        if rsz <= isz:
            continue
        pay = rsz - isz
        idx = region[pay:]
        val = int.from_bytes(idx, "little")
        lens = [(val >> (i * ib)) & ((1 << ib) - 1) for i in range(7)]
        s = sum(lens)
        lane7 = pay - s
        maxlane = max(lens + [lane7]) if lane7 >= 0 else -1
        enc_choice = (math.floor(math.log2(maxlane)) + 1) if maxlane >= 1 else None
        top5 = region[-1] >> 3
        out[ib] = {"sum7": s, "lane7": lane7, "ok_geom": lane7 >= 0,
                   "enc_choice": enc_choice, "choice_match": enc_choice == ib,
                   "top5_match": top5 == ib}
    return out


def check_file(path, inlen=None):
    b = open(path, "rb").read()
    blocks, end = walk_stream(b)
    rec = {"file": os.path.basename(path), "walk_exact": end == len(b) - 1,
           "trailing": (len(b) - end - 1) if end is not None else None,
           "nblocks": len(blocks), "inlen_match": None, "blocks": []}
    if inlen is not None:
        rec["inlen_match"] = sum(x["decoded"] for x in blocks) == inlen
    for blk in blocks:
        if blk["kind"] == "raw":
            rec["blocks"].append({"kind": "raw"})
            continue
        base = blk["pos"]
        rem = len(b) - base
        ds, bso, fo = blk["decoded"], blk["bso"], blk["fo"]
        c = {"C1": rem >= 9, "C2": ds != 0, "C3": ds <= 0x7FFFFFFF,
             "C4": bso >= 9, "C5": bso <= fo, "C6": fo < ds,
             "C7": fo + 10 < rem}
        f = parse_footer(b, blk)
        tc, lc, litc, dc = f["token_count"], f["length_count"], f["literal_count"], f["distance_count"]
        c.update({"C8": tc != 0, "C9": tc <= ds, "C10": lc <= ds,
                  "C11": litc <= ds, "C12": dc <= tc})
        br = byte_region_split(b, blk, f)
        Ln = parse_lanes(b, blk)
        info = {"kind": "comp", "C": c, "Call": all(c.values()),
                "modes": (f["mode_lit"], f["mode_tok"], f["mode_len"], f["mode_dist"]),
                "counts": (tc, lc, litc, dc), "rsv": f["reserved"],
                "br_leftover": br["_leftover"]}
        if not Ln.get("empty") and "error" not in Ln:
            ib = Ln["index_bits"]
            maxlane = max(Ln["lane_lens"])
            enc_choice = math.floor(math.log2(maxlane)) + 1 if maxlane >= 1 else None
            spare = Ln["index_size"] * 8 - 7 * ib
            info["index"] = {"ib": ib, "isz": Ln["index_size"], "pay": Ln["payload_size"],
                             "lens": Ln["lane_lens"], "maxlane": maxlane,
                             "choice_match": enc_choice == ib, "spare": spare,
                             "lane7": Ln["lane_lens"][7]}
            bf = ib_bruteforce(b[base + bso: base + fo])
            alts = [k for k, v in bf.items()
                    if v["ok_geom"] and v["choice_match"] and v["top5_match"]]
            info["index"]["unique"] = (alts == [ib])
            info["index"]["alts"] = alts
        elif Ln.get("empty"):
            info["index"] = "EMPTY"
        else:
            info["index"] = f"ERR {Ln.get('error')}"
        rec["blocks"].append(info)
    return rec


if __name__ == "__main__":
    variety = gen_variety()
    files = sorted(glob.glob(f"{D}/*out_*.lzmesh"))
    pairs = {}
    for p in files:
        base = os.path.basename(p)
        # *_out_TAG.lzmesh -> *_in_TAG.bin with same prefix
        pre, tag = base.split("_out_", 1)
        tag = tag[:-len(".lzmesh")]
        inp = f"{D}/{pre}_in_{tag}.bin"
        pairs[p] = os.path.getsize(inp) if os.path.exists(inp) else None
    nfiles = nwalk = ninlen = 0
    ncomp = nCall = nleftover0 = 0
    nib = nchoice = nunique = nempty = 0
    ibvals = set()
    for p in files:
        r = check_file(p, pairs[p])
        nfiles += 1
        nwalk += r["walk_exact"]
        ninlen += (r["inlen_match"] is not False)
        for blk in r["blocks"]:
            if blk["kind"] != "comp":
                continue
            ncomp += 1
            nCall += blk["Call"]
            nleftover0 += (blk["br_leftover"] == 0)
            ix = blk.get("index")
            if ix == "EMPTY":
                nempty += 1
            elif isinstance(ix, dict):
                nib += 1
                ibvals.add(ix["ib"])
                nchoice += ix["choice_match"]
                nunique += ix["unique"]
                if not blk["Call"] or blk["br_leftover"] != 0 or not ix["choice_match"] or not ix["unique"]:
                    print("ANOMALY", r["file"], blk)
    print(f"files={nfiles} walk_exact={nwalk} inlen_match={ninlen}")
    print(f"comp_blocks={ncomp} Call12={nCall} br_leftover0={nleftover0}")
    print(f"nonempty_bitstreams={nib} empty={nempty} ib_values={sorted(ibvals)}")
    print(f"encoder_choice_match={nchoice}/{nib} ib_unique={nunique}/{nib}")
