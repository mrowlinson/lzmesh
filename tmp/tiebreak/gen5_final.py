#!/usr/bin/env python3
"""gen5 — final: L27 confirm + lazy determinism."""
import subprocess
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/tiebreak"
TIE=f"{D}/mesh_tie"

# L27 same-cost s2: D12=28 D_near=27 D_far=55
P27=bytes(range(0x40,0x40+27))
base27=b"X"+P27+bytes([0xF1])+P27+P27
p=f"{D}/v_tie27_base.bin"
open(p,"wb").write(base27)
r=subprocess.run([TIE,p,"1","10"],capture_output=True,text=True)
print("===== tie27_base n=83 (expect near D27 sym?) =====")
for line in r.stdout.splitlines():
    if any(k in line for k in ["ENCODED","counts:","t[","d[","REPLAY","DET-","END @"]):
        print(line)
print()
# lazy determinism
for name in ["lazy2_tie","lazy2_10v11","lazy2_s2tie"]:
    pp=f"{D}/v_{name}.bin"
    rr=subprocess.run([TIE,pp,"0","10"],capture_output=True,text=True)
    det=[l for l in rr.stdout.splitlines() if "DET-" in l]
    print(f"{name}: {det}")
    encs=set()
    for i in range(5):
        r2=subprocess.run([TIE,pp,"0","0"],capture_output=True,text=True)
        for line in r2.stdout.splitlines():
            if line.startswith("ENC bytes:") or line.startswith("ENC head"):
                encs.add(line)
    print(f"  xproc5 identical={len(encs)==1}")
