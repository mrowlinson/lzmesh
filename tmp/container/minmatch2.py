#!/usr/bin/env python3
"""min-match v2: mixed prefix (text+random), D=1024, L=1..600 — own code"""
import subprocess, os, random
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"; T=f"{D}/sweep"
os.makedirs(T, exist_ok=True)
P_TEXT=4096; P_RAND=4096; P=P_TEXT+P_RAND; DIST=1024; LMAX=600; TOTAL=P+LMAX
# prefix: text + random256
txt_base=b"The quick brown fox jumps over the lazy dog. "
text_part=(txt_base*((P_TEXT//len(txt_base))+1))[:P_TEXT]
rng_r=random.Random(5001)
rand_part=bytes(rng_r.randrange(256) for _ in range(P_RAND))
prefix=text_part+rand_part
assert len(prefix)==P
# pad + baseline random (256)
rng_pad=random.Random(6002); pad_full=bytes(rng_pad.randrange(256) for _ in range(LMAX))
rng_base=random.Random(7003); base_full=bytes(rng_base.randrange(256) for _ in range(LMAX))
def enc_len(data):
    inp=f"{T}/_mm2_in.bin"; out=f"{T}/_mm2_out.bin"
    open(inp,"wb").write(data)
    r=subprocess.run([CRE,"enc",inp,out],capture_output=True,text=True)
    e=int([t.split("=")[1] for t in r.stdout.split() if t.startswith("enc=")][0])
    for p in [inp,out]:
        if os.path.exists(p): os.remove(p)
    return e
log=open(f"{D}/minmatch2.log","w")
log.write(f"P={P} (text{P_TEXT}+rand{P_RAND}) D={DIST} LMAX={LMAX} total={TOTAL}\n")
print(f"P={P} D={DIST} total={TOTAL}")
res=[]
for L in range(1,LMAX+1):
    src_off=P-DIST
    actual=prefix+prefix[src_off:src_off+L]+pad_full[:LMAX-L]
    base=prefix+base_full[:L]+pad_full[:LMAX-L]
    ea=enc_len(actual); eb=enc_len(base); g=eb-ea
    res.append((L,ea,eb,g))
    log.write(f"L={L} ea={ea} eb={eb} gain={g}\n")
    if L<=25 or L%50==0:
        print(f"L={L} ea={ea} eb={eb} gain={g}")
log.close()
print("--- 1..25 ---")
for L,ea,eb,g in res[:25]:
    print(f"L={L} gain={g} ea={ea} eb={eb}")
print("--- marginal ea ---")
prev=None
for L,ea,eb,g in res[:25]:
    if prev is not None: print(f"L={L} dEa={ea-prev}")
    prev=ea
