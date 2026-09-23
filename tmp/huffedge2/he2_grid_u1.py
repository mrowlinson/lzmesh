#!/usr/bin/env python3
"""huffedge2 grid runner — crafts all cells, walk-checks, decodes, logs."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from he2_craft import *

HERE = os.path.dirname(os.path.abspath(__file__))
LOGDIR = os.path.join(HERE, "logs")
os.makedirs(LOGDIR, exist_ok=True)

def meta_for_distinct(vals):
    """Small Kraft-complete meta lengths for distinct packed values set."""
    S = sorted(vals)
    m = [0]*11
    if len(S) == 1:
        # degenerate per S3.8.d: 1-bit codes to value in use + symbol 0 (or 1 if in use is 0)
        v = S[0]
        m[v] = 1
        m[0 if v != 0 else 1] = 1
    elif len(S) == 2:
        for v in S: m[v] = 1
    elif len(S) == 3:
        m[S[0]] = 1; m[S[1]] = 2; m[S[2]] = 2
    else:
        raise ValueError(f"need explicit meta for {len(S)} distinct")
    return m

def run_cell(name, substream, main_lengths, meta_lengths, gbit, symbols,
             decoded_size=70, expect=None):
    """Craft block isolating substream ('len' or 'dist'), walk, decode. Returns record."""
    # derive packed from main+bitmap
    packed = []
    for g in range(32):
        if (gbit >> g) & 1:
            for i in range(8):
                packed.append(main_lengths[8*g+i])
    used = 8*bin(gbit).count("1")
    assert used == len(packed), (used, len(packed))
    k = sum(1 for L in main_lengths if L)
    kraft = kraft10(main_lengths)
    mk, mM = kraftM(meta_lengths), max(meta_lengths)
    bs, info = build_bitstream(meta_lengths, gbit, packed, main_lengths, symbols)
    if substream == "len":
        byte_region = bytes([0x41, 0x07])
        flags = 0 | (0<<3) | (2<<6) | (0<<9)
        tok_c, len_c, lit_c, dist_c = 1, len(symbols), 1, 0
    elif substream == "dist":
        byte_region = bytes([0x41, 0x3F, 36])
        flags = 0 | (0<<3) | (0<<6) | (2<<9)
        tok_c, len_c, lit_c, dist_c = 1, 1, 1, len(symbols)
    else:
        raise ValueError(substream)
    blk, bi = build_block(decoded_size, byte_region, bs, flags, tok_c, len_c, lit_c, dist_c)
    stream = blk + bytes([0xFF])
    ok, wi = walk_clean(stream)
    vpath = os.path.join(HERE, f"vec_{name}.bin")
    open(vpath, "wb").write(stream)
    dec = run_decoder(vpath, 256)
    # parse ret
    ret = None
    for line in dec.splitlines():
        if "ret=" in line:
            # dylib=... ret=70 ...
            for tok in line.split():
                if tok.startswith("ret="):
                    ret = int(tok.split("=")[1])
    verdict = "ACCEPT" if (ret and ret > 0) else ("REJECT" if ret == 0 else "ERROR")
    rec = {
        "name": name, "substream": substream, "k": k, "kraft10": kraft,
        "meta_max": mM, "meta_kraft": mk, "gbit": hex(gbit), "used": used,
        "packed_distinct": sorted(set(packed)), "symbols": symbols,
        "walk_ok": ok, "walk": wi, "block": bi, "bitstream": info,
        "ret": ret, "verdict": verdict, "expect": expect, "decoder_raw": dec.strip(),
    }
    # save raw log
    open(os.path.join(LOGDIR, f"{name}.log"), "w").write(
        f"cell={name} sub={substream} k={k} kraft={kraft} meta_max={mM} meta_kraft={mk}\n"
        f"walk_ok={ok} walk={wi}\nblock={bi} bitstream={info}\ndecoder:\n{dec}")
    print(f"{name}: k={k} kraft={kraft} meta_max={mM} walk={ok} ret={ret} {verdict} (expect {expect})")
    return rec

def main():
    results = []
    # ---- (a) U1 lengths grid: k=1..3 ----
    # k=1: L=4,3,2,1 (64,128,256,512)
    for L, kraft_exp in [(4,64),(3,128),(2,256),(1,512)]:
        ml = [0]*256; ml[60]=L
        packed_vals = {0, L}
        meta = meta_for_distinct(packed_vals)
        results.append(run_cell(f"len_k1_L{L}", "len", ml, meta, 1<<7, [60], expect="REJECT"))
    # k=2: (4,4)=128, (2,2)=512, (1,1)=1024, over=UNCRAFTABLE
    for lens, tag in [((4,4),"k128"),((2,2),"k512"),((1,1),"k1024")]:
        ml=[0]*256; ml[60]=lens[0]; ml[61]=lens[1]
        meta=meta_for_distinct(set([0]+list(lens)))
        exp="ACCEPT" if sum(1<<(10-l) for l in lens)==1024 else "REJECT"
        results.append(run_cell(f"len_k2_{tag}", "len", ml, meta, 1<<7, [60], expect=exp))
    results.append({"name":"len_k2_over2048","substream":"len","verdict":"UNCRAFTABLE",
        "reason":"k=2 max Kraft 1024 (2x len1); 2048 needs k>=4","expect":"N/A"})
    print("len_k2_over2048: UNCRAFTABLE (k=2 max 1024)")
    # k=3: (5,5,4)=128, (3,3,2)=512, (1,2,2)=1024, (1,1,1)=1536 over
    for lens, tag in [((5,5,4),"k128"),((3,3,2),"k512"),((1,2,2),"k1024"),((1,1,1),"k1536over")]:
        ml=[0]*256; ml[60]=lens[0]; ml[61]=lens[1]; ml[62]=lens[2]
        meta=meta_for_distinct(set([0]+list(lens)))
        exp="ACCEPT" if sum(1<<(10-l) for l in lens)==1024 else "REJECT"
        results.append(run_cell(f"len_k3_{tag}", "len", ml, meta, 1<<7, [60], expect=exp))
    # k=4 over 2048 supplementary
    ml=[0]*256
    for s in (60,61,62,63): ml[s]=1
    meta=meta_for_distinct({0,1})
    results.append(run_cell("len_k4_k2048over", "len", ml, meta, 1<<7, [60], expect="REJECT"))

    # ---- (a) U1 distances grid: same ----
    for L in [4,3,2,1]:
        ml=[0]*256; ml[0x00]=L
        meta=meta_for_distinct({0,L} if L!=0 else {0})
        # note: packed values {L,0...} — distinct {0,L}; if L==0 impossible (L>=1)
        results.append(run_cell(f"dist_k1_L{L}", "dist", ml, meta, 1<<0, [0x00], expect="REJECT"))
    for lens, tag in [((4,4),"k128"),((2,2),"k512"),((1,1),"k1024")]:
        ml=[0]*256; ml[0x00]=lens[0]; ml[0x01]=lens[1]
        meta=meta_for_distinct(set([0]+list(lens)))
        exp="ACCEPT" if sum(1<<(10-l) for l in lens)==1024 else "REJECT"
        results.append(run_cell(f"dist_k2_{tag}", "dist", ml, meta, 1<<0, [0x00], expect=exp))
    results.append({"name":"dist_k2_over2048","substream":"dist","verdict":"UNCRAFTABLE",
        "reason":"k=2 max Kraft 1024; 2048 needs k>=4","expect":"N/A"})
    print("dist_k2_over2048: UNCRAFTABLE")
    for lens, tag in [((5,5,4),"k128"),((3,3,2),"k512"),((1,2,2),"k1024"),((1,1,1),"k1536over")]:
        ml=[0]*256; ml[0x00]=lens[0]; ml[0x01]=lens[1]; ml[0x02]=lens[2]
        meta=meta_for_distinct(set([0]+list(lens)))
        exp="ACCEPT" if sum(1<<(10-l) for l in lens)==1024 else "REJECT"
        results.append(run_cell(f"dist_k3_{tag}", "dist", ml, meta, 1<<0, [0x00], expect=exp))
    ml=[0]*256
    for s in (0,1,2,3): ml[s]=1
    meta=meta_for_distinct({0,1})
    results.append(run_cell("dist_k4_k2048over", "dist", ml, meta, 1<<0, [0x00], expect="REJECT"))

    json.dump(results, open(os.path.join(HERE,"grid_u1.json"),"w"), indent=1)
    print(f"saved {len(results)} U1 records")

if __name__ == "__main__":
    main()
