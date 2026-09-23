#!/usr/bin/env python3
"""gen_simple.py — first rep-probe candidates. writes inputs, encodes via harness, parses.
usage: python3 gen_simple.py
"""
import os, subprocess, struct

H="./repslots_probe"
def enc(data: bytes, algo=0xE05, tag="t"):
    ip=f"in_{tag}.bin"; op=f"out_{tag}.bin"
    open(ip,'wb').write(data)
    r=subprocess.run([H,"encode",hex(algo),ip,op],capture_output=True,text=True)
    # print stderr line
    print(f"[{tag}] in={len(data)} {r.stderr.strip()} {r.stdout.strip().splitlines()[0] if r.stdout.strip() else ''}")
    return op

def run_parse(op):
    r=subprocess.run(["python3","parse_block.py",op],capture_output=True,text=True)
    print(r.stdout)

# T1: two copies of 12B pattern at distance 20
# layout: hdr 16 unique + P1(12) + gap(8) + P2(12 same as P1) + tail 16 unique
hdr=bytes(range(0x10,0x20))
P1=b"HelloWorld12"  # 12B
gap=b"ABCDEFGH"     # 8B
P2=P1
tail=bytes(range(0x30,0x40))
data=hdr+P1+gap+P2+tail
print("T1 len",len(data),"expect P2 matches P1 at D=",len(gap)+len(P1))
op=enc(data,tag="T1")
run_parse(op)
