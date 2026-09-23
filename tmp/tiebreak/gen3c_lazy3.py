#!/usr/bin/env python3
"""gen3c — lazy tie confirmations: 10v11 tie, s2 bucket tie, short M0."""
import subprocess
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/tiebreak"
TIE=f"{D}/mesh_tie"
def show(name, data):
    p=f"{D}/v_{name}.bin"
    open(p,"wb").write(data)
    r=subprocess.run([TIE,p,"1","0"],capture_output=True,text=True)
    print(f"===== {name} n={len(data)} =====")
    for line in r.stdout.splitlines():
        if any(k in line for k in ["ENCODED","WALK result","COMP blk","flags=","counts:","bitstream","lit[","tok[","t[","len[","dis[","d[","REPLAY","byte-cursor","END @","DECODED","RAW @"]):
            print(line)
    print()

a0=0x60; O=bytes(range(0x70,0x78)); b8=0x80; b9=0x81; X=0x90; Y=0x91; c=0xA0
pre=b"A"*100
# 10v11 tie: X=b8 (M0=10), c=Y (M1=11)
lazy10v11=bytes([a0])+O+bytes([b8])+O+bytes([b8,b9,Y])+bytes([a0])+O+bytes([b8,b9,Y])
show("lazy2_10v11", pre+lazy10v11)
# s2 tie: Fc=13 zeros? use distinct bytes 0xD0..; p=134 D0=34 D1=25
Fc13=bytes([0xD0+i for i in range(13)])
lazy_s2=bytes([a0])+O+bytes([X])+O+bytes([b8,b9,Y])+Fc13+bytes([a0])+O+bytes([b8,b9,c])
print("s2: q0=100 q1=110 p=134 D0=34 D1=25")
show("lazy2_s2tie", pre+lazy_s2)
