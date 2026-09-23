#!/usr/bin/env python3
"""gen3b — lazy tie with A*100 prefix to force COMPRESSED. M0 len9 D21 vs M1 len10 D12, both s1."""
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
    return r.stdout

a0=0x60; O=bytes(range(0x70,0x78)); b8=0x80; b9=0x81; X=0x90; Y=0x91; c=0xA0
pre=b"A"*100
lazy=bytes([a0])+O+bytes([X])+O+bytes([b8,b9,Y])+bytes([a0])+O+bytes([b8,b9,c])
# q0=100 q1=110 p=121
print(f"q0=100 q1=110 p=121 D0=21 D1=12 n={100+len(lazy)}")
o=show("lazy2_tie", pre+lazy)
# M1=11 control: c=Y
lazy11=bytes([a0])+O+bytes([X])+O+bytes([b8,b9,Y])+bytes([a0])+O+bytes([b8,b9,Y])
show("lazy2_M1long", pre+lazy11)
# M0=10 M1=10 (X=b8): M0 strictly better
lazyM0=bytes([a0])+O+bytes([b8])+O+bytes([b8,b9,Y])+bytes([a0])+O+bytes([b8,b9,c])
show("lazy2_M0long", pre+lazyM0)
