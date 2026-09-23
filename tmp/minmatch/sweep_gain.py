#!/usr/bin/env python3
"""Gain curve sweep L=1..40, fixed distance, compressible-head to force comp blocks.
Own code. Parses with walk.py (own framing).
"""
import os, random, struct, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import walk, parse_footer, split_byte_region, decode_token_byte

HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.join(HERE, "mm_probe")

def encode(data, alg_hex="e05"):
    inp = os.path.join(HERE, "_sweep_in.bin")
    outp = os.path.join(HERE, "_sweep_out.lz")
    open(inp, "wb").write(data)
    r = subprocess.run([PROBE, alg_hex, inp, outp], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"probe fail: {r.stderr}")
    parts = r.stdout.strip().split()
    enc_size, dec_size, ok, ds, es = int(parts[0]), int(parts[1]), int(parts[2]), int(parts[3]), int(parts[4])
    blob = open(outp, "rb").read()
    assert len(blob) == enc_size, f"blob len {len(blob)} != {enc_size}"
    return enc_size, dec_size, ok, blob

def gen_case(L, D, seed=1234, ctrl=False, H=256, TAILN=32, P1N=40):
    """HEAD + P1(40) + GAP(D-40) + P2(L) + TAIL(32). P2==P1[:L] unless ctrl."""
    assert D > P1N
    rng = random.Random(seed)
    head = b'A' * H
    p1 = bytes(rng.randrange(256) for _ in range(P1N))
    # avoid head-like runs in p1: resample any byte == 0x41? keep as is but check later
    gap = bytes(rng.randrange(256) for _ in range(D - P1N))
    if ctrl:
        p2 = bytes(rng.randrange(256) for _ in range(L))
        # ensure p2 != p1[:L] (avoid accidental equality for tiny L)
        if L > 0 and p2 == p1[:L]:
            p2 = bytes([(p2[0] ^ 0xFF)] + list(p2[1:])) if L > 1 else bytes([(p2[0] ^ 0xFF)])
    else:
        p2 = p1[:L]
    tail = bytes(rng.randrange(256) for _ in range(TAILN))
    return head + p1 + gap + p2 + tail, {"head": H, "p1": P1N, "gap": D-P1N, "L": L, "tail": TAILN, "D": D}

def analyze(blob, in_len):
    blocks, ok, err = walk(blob)
    assert ok, f"walk fail: {err}"
    tot = sum(b["raw_size"] for b in blocks)
    assert tot == in_len, f"walk sum {tot} != in_len {in_len}"
    assert blob[-1] == 0xFF, "no terminator"
    info = {"nblocks": len(blocks), "types": [b["type"] for b in blocks]}
    if len(blocks) == 1 and blocks[0]["type"] == "comp":
        f = parse_footer(blob, blocks[0])
        info.update({"flags": f["flags"], "modes": f["modes"], "tc": f["tc"],
                     "ll": f["lc_len"], "li": f["lc_lit"], "dc": f["dc"],
                     "brlen": len(f["byte_region"]), "bslen": len(f["bitstream"])})
        sp = split_byte_region(f)
        info["br_consumed"] = sp["_consumed"]
        # token bytes if RAW/REPEAT visible
        toks = sp.get("tok")
        if toks is not None:
            info["tokens_hex"] = toks.hex()
            info["tokens_dec"] = [decode_token_byte(b) for b in toks]
            # for REPEAT mode, toks is 1 byte but count may be >1: expand note
            if f["modes"][1] == 1 and f["tc"] > 1:
                info["tokens_note"] = f"REPEAT x{f['tc']}"
        else:
            info["tokens_hex"] = None
        lens = sp.get("len")
        info["lens_hex"] = lens.hex() if lens is not None else None
        dists = sp.get("dist")
        info["dists_hex"] = dists.hex() if dists is not None else None
        info["lit_len"] = len(sp["lit"]) if sp["lit"] is not None else None
    return info

if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--alg", default="e05")
    ap.add_argument("--D", type=int, default=512)
    ap.add_argument("--L0", type=int, default=1)
    ap.add_argument("--L1", type=int, default=40)
    ap.add_argument("--seed", type=int, default=1234)
    ap.add_argument("--H", type=int, default=256)
    args = ap.parse_args()
    print(f"# alg=0x{args.alg} D={args.D} H={args.H} seed={args.seed}")
    print("# L test_size ctrl_size gain test_tc ctrl_tc test_dc ctrl_dc test_modes test_toks ctrl_toks test_ok")
    for L in range(args.L0, args.L1+1):
        data_t, _ = gen_case(L, args.D, seed=args.seed, ctrl=False, H=args.H)
        data_c, _ = gen_case(L, args.D, seed=args.seed, ctrl=True, H=args.H)
        assert len(data_t) == len(data_c)
        et, dt, okt, blobt = encode(data_t, args.alg)
        ec, dc, okc, blobc = encode(data_c, args.alg)
        gain = ec - et
        it = analyze(blobt, len(data_t))
        ic = analyze(blobc, len(data_c))
        tt = it.get("tokens_hex", "?")
        tc_ = ic.get("tokens_hex", "?")
        print(f"{L} {et} {ec} {gain} {it.get('tc','?')} {ic.get('tc','?')} {it.get('dc','?')} {ic.get('dc','?')} "
              f"{it.get('modes','?')} {tt} {tc_} {okt}{okc}")
        # detailed token decode for test on step boundary
        if it.get("tokens_dec") is not None and len(it["tokens_dec"]) <= 4:
            print(f"#   test toks: {it['tokens_dec']} lens={it.get('lens_hex')} dists={it.get('dists_hex')} bslen={it.get('bslen')}")
