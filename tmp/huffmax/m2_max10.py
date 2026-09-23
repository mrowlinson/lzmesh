#!/usr/bin/env python3
"""m2_max10.py — Item 2: maxlen-10 Kraft==1 Apple tables → accept?
Decodes all max-10 files found in survey, verifies output.
Also details one max-10 table (histogram, Kraft fraction).
"""
import sys, subprocess, glob
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmax')
from mutate import decode_file
import os
SCRATCH='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmax'

# max-10 files from survey2.txt (main_max=10)
max10_cases=[
    ('corp2/sparse60k.bin.0xE09.lzmesh','corp2/sparse60k.bin'),
    ('corp2/zipf60k.bin.0xE01.lzmesh','corp2/zipf60k.bin'),
    ('corp2/zipf60k.bin.0xE05.lzmesh','corp2/zipf60k.bin'),
    ('corp2/zipf60k.bin.0xE09.lzmesh','corp2/zipf60k.bin'),
]
for enc,orig in max10_cases:
    ep=f'{SCRATCH}/{enc}'; op=f'{SCRATCH}/{orig}'
    ret,out,err=decode_file(ep)
    ob=open(out,'rb').read() if ret>0 else b''
    oo=open(op,'rb').read()
    print(f"M2 {enc}: dec_ret={ret} input_len={len(oo)} match={ob==oo} :: {err}")

# detail one max-10 table
print("== detail zipf E05 blk0 sub0 ==")
sys.path.insert(0,SCRATCH)
from hdrwalk import Lane, build_table, decode_one, kraft_sum, kraft1024
from mutate import Block, find_block
import struct
def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
from collections import Counter
path=f'{SCRATCH}/corp2/zipf60k.bin.0xE05.lzmesh'
b=open(path,'rb').read()
pos=find_block(b,0)
bl=Block(b,pos)
payload=bytes(b[bl.base:bl.base+bl.ps])
lanes=[]; off=0
for L in bl.lens:
    lanes.append(Lane(payload[off:off+L]+b'\x00'*8)); off+=L
meta=[lanes[0].get(3) for _ in range(11)]
gbits=lanes[0].get(32)
mtab,mmax,_,_=build_table(meta)
used=8*bin(gbits).count('1')
lds=[decode_one(lanes[i%8],mtab,mmax) for i in range(used)]
full=[0]*256; it=iter(lds)
for g in range(32):
    if (gbits>>g)&1:
        for k in range(8): full[8*g+k]=next(it)
print(f"meta={meta} maxmeta={max(meta)} metaK={kraft_sum(meta)}")
print(f"bitmap=0x{gbits:08x} used={used}")
print(f"main max={max(full)} K={kraft_sum(full)} k1024={kraft1024(full)} nz={sum(1 for x in full if x)}")
print(f"hist={sorted(Counter(full).items())}")
# which symbols have len 10?
tens=[i for i,L in enumerate(full) if L==10]
print(f"len10 symbols n={len(tens)} e.g.{tens[:16]}")
