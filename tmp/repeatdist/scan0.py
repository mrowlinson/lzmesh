#!/usr/bin/env python3
"""Scan simple patterns for footer modes. Own gen + enc + parse."""
import subprocess, os, struct
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/repeatdist"
ENC=D+"/enc"
import sys
sys.path.insert(0,D)
from parse import parse

def enc_bytes(data, sel=0xE05, tag="t"):
    inp=f"{D}/_s_{tag}.bin"; out=f"{D}/_s_{tag}.lz"
    open(inp,"wb").write(data)
    p=subprocess.run([ENC,inp,out,hex(sel)],capture_output=True,text=True)
    print(p.stdout.strip(), f"tag={tag} len={len(data)}")
    if os.path.getsize(out)==0:
        print("  enc empty/fail"); return None
    r=parse(out,verbose=True)
    print(f"  WALK {'OK' if r['ok'] else 'FAIL'}")
    return r

if __name__=="__main__":
    # pure runs threshold
    for n in [21,22,23,64,1000]:
        print(f"\n=== A*{n} ===")
        enc_bytes(b"A"*n, tag=f"A{n}")
    for n in [100,1000,10000]:
        print(f"\n=== AB*{n} ===")
        enc_bytes(b"AB"*(n//2), tag=f"AB{n}")
    for per in [3,4,8,16,64]:
        print(f"\n=== period {per} x2000 ===")
        pat=bytes((65+(i%26)) for i in range(per))
        enc_bytes(pat*2000, tag=f"per{per}")
