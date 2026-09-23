#!/usr/bin/env python3
"""large-D length sweep: D=4M/12M, L=256..65536 — own code"""
import subprocess, os, random, time
D="/Users/mrowlinson/Projects/LZMESH/tmp/re/container"
CRE=f"{D}/cre"; T=f"{D}/sweep"
def enc_len(data, tag):
    inp=f"{T}/_ld_{tag}_in.bin"; out=f"{T}/_ld_{tag}_out.bin"
    open(inp,"wb").write(data)
    r=subprocess.run([CRE,"enc",inp,out],capture_output=True,text=True)
    e=int([t.split("=")[1] for t in r.stdout.split() if t.startswith("enc=")][0])
    for p in [inp,out]:
        if os.path.exists(p): os.remove(p)
    return e
import sys
for dist, seed in [(4194304,4204304),(12582912,12592912)]:
    print(f"=== D={dist} seed={seed} ===", flush=True)
    rng=random.Random(seed); t0=time.time()
    prefix=bytes(rng.randrange(256) for _ in range(dist))
    print(f"gen {time.time()-t0:.1f}s", flush=True)
    for L in [256,512,1024,2048,4096,8192,16384,32768,65536]:
        actual=prefix+prefix[:L]
        rng2=random.Random(seed+999+L); baseline=prefix+bytes(rng2.randrange(256) for _ in range(L))
        ea=enc_len(actual,f"a{L}"); eb=enc_len(baseline,f"b{L}")
        print(f"D={dist} L={L} ea={ea} eb={eb} gain={eb-ea}", flush=True)
