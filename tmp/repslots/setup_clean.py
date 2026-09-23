#!/usr/bin/env python3
"""setup_clean.py — build disjoint-range setup for 4 distinct new_dist, verify."""
import subprocess
H="./repslots_probe"
def enc(data, tag):
    open(f"in_{tag}.bin",'wb').write(data)
    r=subprocess.run([H,"encode","0xE05",f"in_{tag}.bin",f"out_{tag}.bin"],capture_output=True,text=True)
    print(f"[{tag}] in={len(data)} {r.stderr.strip()}")
    return f"out_{tag}.bin"
def parse(op):
    r=subprocess.run(["python3","parse_block.py",op],capture_output=True,text=True)
    print(r.stdout)
    return r.stdout

hdr=bytes(range(0xF0,0x100))          # 16
A1=bytes(range(0x00,0x10))            # 16
gapA=bytes(range(0xE0,0xE4))          # 4
A2=A1                                 # D=20
B1=bytes(range(0x10,0x20))            # 16
gapB=bytes(range(0xE4,0xEC))          # 8
B2=B1                                 # D=24
C1=bytes(range(0x20,0x30))            # 16
gapC=bytes(range(0xD0,0xDC))          # 12
C2=C1                                 # D=28
D1=bytes(range(0x30,0x40))            # 16
gapD=bytes(range(0xC0,0xD0))          # 16
D2=D1                                 # D=32
tail=bytes(range(0xA0,0xB0))          # 16
# layout lengths
parts=[("hdr",hdr),("A1",A1),("gapA",gapA),("A2",A2),("B1",B1),("gapB",gapB),("B2",B2),("C1",C1),("gapC",gapC),("C2",C2),("D1",D1),("gapD",gapD),("D2",D2),("tail",tail)]
pos=0
for n,p in parts:
    print(f"{n:5} pos {pos:3} len {len(p)}")
    pos+=len(p)
print("total",pos)
data=b"".join(p for _,p in parts)
op=enc(data,"CLEAN")
parse(op)
