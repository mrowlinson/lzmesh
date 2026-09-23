#!/usr/bin/env python3
"""min-match sweep L=1..600 at D=1024 — own code"""
import subprocess, os, random
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"; T=f"{D}/sweep"
os.makedirs(T, exist_ok=True)

P=8192; DIST=1024; LMAX=600
TOTAL=P+LMAX
# fixed prefix: random over alphabet 4 (bytes 0..3 -> map to A-D for readability? use 0..3 raw)
rng_pre=random.Random(1001)
prefix=bytes(rng_pre.randrange(4) for _ in range(P))
# pad: random over 4, fixed
rng_pad=random.Random(2002)
pad_full=bytes(rng_pad.randrange(4) for _ in range(LMAX))
# baseline random match region: random over 4, fixed seed per L? Use one long random, slice.
rng_base=random.Random(3003)
base_rand_full=bytes(rng_base.randrange(4) for _ in range(LMAX))

def enc_len(data):
    inp=f"{T}/_mm_in.bin"; out=f"{T}/_mm_out.bin"
    open(inp,"wb").write(data)
    r=subprocess.run([CRE,"enc",inp,out],capture_output=True,text=True)
    # parse enc=
    e=int([t.split("=")[1] for t in r.stdout.split() if t.startswith("enc=")][0])
    for p in [inp,out]:
        if os.path.exists(p): os.remove(p)
    return e

log=open(f"{D}/minmatch.log","w")
log.write(f"P={P} D={DIST} LMAX={LMAX} total={TOTAL}\n")
print(f"P={P} D={DIST} total={TOTAL}")
results=[]
for L in range(1, LMAX+1):
    # actual: prefix + copy(L from P-D) + pad[0:600-L]
    src_off=P-DIST
    copy_part=prefix[src_off:src_off+L]
    actual=prefix+copy_part+pad_full[:LMAX-L]
    assert len(actual)==TOTAL
    # baseline: prefix + base_rand[L] + pad
    base=prefix+base_rand_full[:L]+pad_full[:LMAX-L]
    ea=enc_len(actual); eb=enc_len(base)
    gain=eb-ea
    results.append((L,ea,eb,gain))
    log.write(f"L={L} actual_enc={ea} base_enc={eb} gain={gain}\n")
    if L<=20 or L%50==0 or (5<=L<=15):
        print(f"L={L} ea={ea} eb={eb} gain={gain}")
log.close()
# find step: first L where gain jumps? print gains 1..30
print("--- gains 1..30 ---")
for L,ea,eb,g in results[:30]:
    print(f"L={L} gain={g} ea={ea} eb={eb}")
# also marginal: ea(L)-ea(L-1)
print("--- marginal actual cost ---")
prev=None
for L,ea,eb,g in results[:30]:
    if prev is not None:
        print(f"L={L} dEa={ea-prev}")
    prev=ea
