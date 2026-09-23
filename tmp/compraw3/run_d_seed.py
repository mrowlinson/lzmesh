"""run_d — sea-seed test: 3 new seeds x sizes 39/41/47 @P2000 e05+e01."""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/compraw3")
from c3lib import *
SEEDS = [0x1, 0x12345678, 0xDEADBEEF]
SIZES = [39, 41, 47]
POS = 2000
for seed in SEEDS:
    print(f"--- sea {seed:#x} ---")
    for sz in SIZES:
        for algo in ["e05", "e01"]:
            data = island_input(sz, POS, "A", seed=seed)
            tag = f"d_S{seed:x}_P{POS}_S{sz}_{algo}"
            r = run_enc(data, algo, tag)
            enc = r["enc"]
            w = walk(enc)
            b0 = w["blocks"][0]
            if b0["tag"]==0x00:
                print(f"seed={seed:#x} S{sz} {algo} R enc={len(enc)} sha={sha8(enc)}")
            else:
                pc = parse_comp(enc, b0)
                toks=pc["parts"]["toks"]; lens=pc["parts"]["lens"]
                m0="?"; l0="?"
                if isinstance(toks,bytes):
                    dec,_=decode_lens(toks,lens)
                    if dec:
                        m0=dec[0].get("mlen"); l0=dec[0].get("lit_run")
                print(f"seed={seed:#x} S{sz} {algo} C enc={len(enc)} L={pc['litc']} t={pc['tc']} m0={m0} l0={l0} sha={sha8(enc)}")
print("DONE_D")
