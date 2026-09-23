#!/usr/bin/env python3
"""gen2b — two-new same-cost tie, L=25 f1=1 f2=0. D12=26 D_near=25 D_far=51. All sb2."""
import subprocess
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/tiebreak"
TIE=f"{D}/mesh_tie"
def show(name, data, det=0):
    p=f"{D}/v_{name}.bin"
    open(p,"wb").write(data)
    r=subprocess.run([TIE,p,"1",str(det)],capture_output=True,text=True)
    print(f"===== {name} n={len(data)} =====")
    for line in r.stdout.splitlines():
        if any(k in line for k in ["ENCODED","WALK result","COMP blk","flags=","counts:","bitstream","lit[","tok[","t[","len[","dis[","d[","REPLAY","byte-cursor","END @","DECODED","RAW @","DET-","payload","by/default"]):
            print(line)
    print()
    return r.stdout

P=bytes(range(0x50,0x50+25))  # 25 unique
F1=bytes([0xF1])
base=b"X"+P+F1+P+P
print(f"P0={P[0]:02x} F1={F1[0]:02x} len={len(base)} p1=1 p2={1+25+1} p3={1+25+1+25}")
print(f"D12=26 D_near=25 D_far=51")
o=show("tie25_base", base, det=10)
# cross-process x5
import subprocess as sp
encs=[]
for i in range(5):
    rr=sp.run([TIE,f"{D}/v_tie25_base.bin","0","0"],capture_output=True,text=True)
    for line in rr.stdout.splitlines():
        if line.startswith("ENC bytes:") or line.startswith("ENC head"):
            encs.append(line)
print(f"xproc identical={len(set(encs))==1} n={len(encs)}")
for e in encs[:2]: print(e[:150])
