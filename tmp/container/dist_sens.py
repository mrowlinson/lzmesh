#!/usr/bin/env python3
"""distance sensitivity for L=50 — own code"""
import subprocess, os, random
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"; T=f"{D}/sweep"
def enc_len(data):
    inp=f"{T}/_ds_in.bin"; out=f"{T}/_ds_out.bin"
    open(inp,"wb").write(data)
    r=subprocess.run([CRE,"enc",inp,out],capture_output=True,text=True)
    e=int([t.split("=")[1] for t in r.stdout.split() if t.startswith("enc=")][0])
    for p in [inp,out]:
        if os.path.exists(p): os.remove(p)
    return e
P_TEXT=4096; P_RAND=8192; P=P_TEXT+P_RAND; L=50; LMAX=600
txt_base=b"The quick brown fox jumps over the lazy dog. "
text_part=(txt_base*((P_TEXT//len(txt_base))+1))[:P_TEXT]
rng_r=random.Random(5001); rand_part=bytes(rng_r.randrange(256) for _ in range(P_RAND))
prefix=text_part+rand_part
rng_pad=random.Random(6002); pad_full=bytes(rng_pad.randrange(256) for _ in range(LMAX))
rng_base=random.Random(7003); base_full=bytes(rng_base.randrange(256) for _ in range(LMAX))
print(f"P={P} L={L}")
for dist in [256,512,768,1024,1280,1536,1792,2048,2304,2560,3072,4096,6144,8192]:
    src_off=P-dist
    if src_off+L>P: print(f"D={dist} SKIP"); continue
    actual=prefix+prefix[src_off:src_off+L]+pad_full[:LMAX-L]
    base=prefix+base_full[:L]+pad_full[:LMAX-L]
    ea=enc_len(actual); eb=enc_len(base)
    print(f"D={dist} ea={ea} eb={eb} gain={eb-ea}")
