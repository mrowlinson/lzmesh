#!/usr/bin/env python3
"""min-match confirmatory: D=256,2048,4096 + seed2 — own code"""
import subprocess, os, random
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"; T=f"{D}/sweep"
def enc_len(data):
    inp=f"{T}/_mmc_in.bin"; out=f"{T}/_mmc_out.bin"
    open(inp,"wb").write(data)
    r=subprocess.run([CRE,"enc",inp,out],capture_output=True,text=True)
    e=int([t.split("=")[1] for t in r.stdout.split() if t.startswith("enc=")][0])
    for p in [inp,out]:
        if os.path.exists(p): os.remove(p)
    return e

def sweep(dist, lmax, seed_pre, seed_pad, seed_base, label):
    P_TEXT=4096; P_RAND=4096; P=P_TEXT+P_RAND; TOTAL=P+lmax
    txt_base=b"The quick brown fox jumps over the lazy dog. "
    text_part=(txt_base*((P_TEXT//len(txt_base))+1))[:P_TEXT]
    rng_r=random.Random(seed_pre)
    rand_part=bytes(rng_r.randrange(256) for _ in range(P_RAND))
    prefix=text_part+rand_part
    rng_pad=random.Random(seed_pad); pad_full=bytes(rng_pad.randrange(256) for _ in range(lmax))
    rng_base=random.Random(seed_base); base_full=bytes(rng_base.randrange(256) for _ in range(lmax))
    print(f"--- {label} D={dist} LMAX={lmax} ---")
    for L in list(range(1,26))+[50,100,200,400,600][:5 if lmax>=600 else 3]:
        if L>lmax: continue
        src_off=P-dist
        if src_off+L>P: 
            print(f"L={L} SKIP overlap"); continue
        actual=prefix+prefix[src_off:src_off+L]+pad_full[:lmax-L]
        base=prefix+base_full[:L]+pad_full[:lmax-L]
        ea=enc_len(actual); eb=enc_len(base); g=eb-ea
        print(f"L={L} ea={ea} eb={eb} gain={g}")

sweep(2048,600,5001,6002,7003,"D2048-seedA")
sweep(4096,600,5001,6002,7003,"D4096-seedA")
sweep(1024,600,9001,9002,9003,"D1024-seedB")
sweep(256,200,5001,6002,7003,"D256-short")
