#!/usr/bin/env python3
"""gen4c — s0 threshold (L5,6 D5) + det for min."""
import subprocess
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/tiebreak"
TIE=f"{D}/mesh_tie"
def test(L, dist):
    F1len=dist-L
    P=bytes([0x50+i for i in range(L)])
    F0=bytes([0xA0+i for i in range(10)])
    F1=bytes([0xB0+i for i in range(F1len)])
    S=bytes([0xC0,0xC1])
    if len(F1)>0: assert S[0]!=F1[0]
    else: assert S[0]!=P[0]
    pre=b"A"*100
    data=pre+F0+P+F1+P+S
    name=f"minL{L}D{dist}"
    p=f"{D}/v_{name}.bin"
    open(p,"wb").write(data)
    r=subprocess.run([TIE,p,"1","0"],capture_output=True,text=True)
    print(f"===== L={L} D={dist} n={len(data)} =====")
    for line in r.stdout.splitlines():
        if any(k in line for k in ["ENCODED","counts:","t[","d[","REPLAY","END @"]):
            print(line)
    print()
test(5,5); test(5,8); test(6,8); test(7,8)
# det
import subprocess as sp
for name in ["minL7D12","minL6D12"]:
    pp=f"{D}/v_{name}.bin"
    rr=sp.run([TIE,pp,"0","5"],capture_output=True,text=True)
    print(f"{name}: {[l for l in rr.stdout.splitlines() if 'DET-' in l]}")
