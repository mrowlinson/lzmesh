#!/usr/bin/env python3
"""cell C3: remove group w/o replacement -> kraft incomplete -> REJECT?"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import run_dec, walk, parse_footer
from huffparse import parse_block_huff
HERE=os.path.dirname(os.path.abspath(__file__))
two=open(os.path.join(HERE,"B_base_two.lzm"),"rb").read()
clean,blks,_=walk(two)
def set_gb(data_bytes, blk, new_gb):
    ypos=blk["pos"]; bo=blk["bitstream_offset"]; off=ypos+bo
    m=bytearray(data_bytes)
    for i in range(32):
        p=33+i; idx=off+p//8; bit=p%8
        v=(new_gb>>i)&1
        if v: m[idx]|=(1<<bit)
        else: m[idx]&=~(1<<bit)
    return bytes(m)
# C3: gb 0x3 -> 0x1 (drop group1)
mut=set_gb(two, blks[1], 0x1)
cleanm,blksm,errm=walk(mut)
print(f"C3 walk clean={cleanm} err={errm}")
fYm=parse_footer(mut, blksm[1])
okm,errm2,detm=parse_block_huff(mut, blksm[1], fYm)
print(f"C3 parse ok={okm} err={errm2}")
if detm:
    s0=detm["subs"][0]
    print(f" lit meta={s0.get('meta_lens')} gb=0x{s0.get('group_bitmap',0):08x} used={s0.get('used')} kraft={s0.get('kraft')} err={s0.get('error')}")
okd,nd,outd,sod,sed=run_dec(mut)
print(f"C3 decode {sod} {sed} ok={okd} n={nd}")
open(os.path.join(HERE,"C3_drop1.lzm"),"wb").write(mut)
