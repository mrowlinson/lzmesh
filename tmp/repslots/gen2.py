#!/usr/bin/env python3
"""gen2.py — multi-match compressible inputs to force COMP blocks"""
import subprocess
H="./repslots_probe"
def enc(data: bytes, tag):
    ip=f"in_{tag}.bin"; op=f"out_{tag}.bin"
    open(ip,'wb').write(data)
    r=subprocess.run([H,"encode","0xE05",ip,op],capture_output=True,text=True)
    print(f"[{tag}] in={len(data)} {r.stderr.strip()}")
    return op
def parse(op):
    r=subprocess.run(["python3","parse_block.py",op],capture_output=True,text=True)
    print(r.stdout)

# T2: two distinct-distance matches
hdr=bytes(range(0x10,0x20))          # 16
P1=b"P1-0123456789AB"                 # 15? make 16
P1=b"PATTERN-ONE-1234"                # 16
gap1=b"wxyz"                          # 4
P1c=P1                                # D=20
P2=b"PATTERN-TWO-5678"                # 16
gap2=b"12345678"                      # 8
P2c=P2                                # D=24
tail=bytes(range(0xA0,0xB0))          # 16
data=hdr+P1+gap1+P1c+P2+gap2+P2c+tail
print("T2 len",len(data),"D1=20 D2=24")
op=enc(data,"T2")
parse(op)
