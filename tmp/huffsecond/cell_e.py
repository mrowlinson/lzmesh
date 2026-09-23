#!/usr/bin/env python3
"""cell E: HUFF after raw ref earlier table?"""
import os, sys, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from walk import run_dec, walk, parse_footer
from huffparse import parse_block_huff
HERE=os.path.dirname(os.path.abspath(__file__))
two=open(os.path.join(HERE,"B_base_two.lzm"),"rb").read()
clean,blks,_=walk(two)
X=two[blks[0]["pos"]:blks[0]["pos"]+blks[0]["len"]]
Y=two[blks[1]["pos"]:blks[1]["pos"]+blks[1]["len"]]
xds=blks[0]["decoded_size"]; yds=blks[1]["decoded_size"]
print(f"X ds={xds} len={len(X)} Y ds={yds} len={len(Y)}")
def raw_block(ds, fill=0):
    return struct.pack("<BI",0,ds)+bytes([fill])*ds

# E1: R+Y_valid, R ds=xds zeros
R=raw_block(xds,0)
e1=R+Y+b"\xff"
clean1,blks1,err1=walk(e1)
print(f"E1 R+Y walk clean={clean1} err={err1} len={len(e1)}")
for b in blks1: print(" ",b)
# parse Y in E1 (should be valid, same table as base Y)
fY=parse_footer(e1, blks1[1])
okp,errp,detp=parse_block_huff(e1, blks1[1], fY)
print(f"E1 Y parse ok={okp} err={errp}")
if okp:
    print(f" Y tokens gb=0x{detp['subs'][1]['group_bitmap']:08x}")
ok1,n1,out1,so1,se1=run_dec(e1)
print(f"E1 decode {so1} {se1} ok={ok1} n={n1} exp={xds+yds} match_len={n1==xds+yds if ok1 else False}")
open(os.path.join(HERE,"E1_rawY.lzm"),"wb").write(e1)
if out1: open(os.path.join(HERE,"E1_rawY.out"),"wb").write(out1)

# E1b control: X+R+Y_valid (HUFF, raw1000, HUFF valid) -> ACCEPT?
R2=raw_block(1000,0x41)
e1b=X+R2+Y+b"\xff"
clean1b,blks1b,err1b=walk(e1b)
print(f"\nE1b X+R+Y_valid walk clean={clean1b} err={err1b} len={len(e1b)}")
for b in blks1b: print(" ",b)
ok1b,n1b,out1b,so1b,se1b=run_dec(e1b)
print(f"E1b decode {so1b} {se1b} ok={ok1b} n={n1b} exp={xds+1000+yds} match={n1b==xds+1000+yds if ok1b else False}")
open(os.path.join(HERE,"E1b_XRY.lzm"),"wb").write(e1b)
if out1b: open(os.path.join(HERE,"E1b_XRY.out"),"wb").write(out1b)

# E2: X+R+Y_broken (B1_zero5 style: zero lane0 5 bytes in Y)
# locate Y lane0 off in E1b layout: Y pos = len(X)+len(R2)
ypos_e1b=len(X)+len(R2)
# Y header: bo at ypos+5
bo=struct.unpack_from("<H",e1b,ypos_e1b+5)[0]
lane0_off=ypos_e1b+bo
print(f"\nE2 lane0_off={lane0_off} bo={bo} ypos={ypos_e1b}")
m=bytearray(e1b)
print(f" orig5={bytes(m[lane0_off:lane0_off+5]).hex()}")
m[lane0_off:lane0_off+5]=b"\x00"*5
e2=bytes(m)
clean2,blks2,err2=walk(e2)
print(f"E2 X+R+Y_broken walk clean={clean2} err={err2} len={len(e2)}")
for b in blks2: print(" ",b)
# parse Y_broken
fYb=parse_footer(e2, blks2[2])
okpb,errpb,detpb=parse_block_huff(e2, blks2[2], fYb)
print(f"E2 Y_broken parse ok={okpb} err={errpb}")
if detpb:
    s0=detpb["subs"][0]
    print(f" lit meta={s0.get('meta_lens')} gb=0x{s0.get('group_bitmap',0):08x} err={s0.get('error')}")
ok2,n2,out2,so2,se2=run_dec(e2)
print(f"E2 decode {so2} {se2} ok={ok2} n={n2} (expect REJECT 0, no pre-raw fallback)")
open(os.path.join(HERE,"E2_XRYbroken.lzm"),"wb").write(e2)
if out2: open(os.path.join(HERE,"E2_XRYbroken.out"),"wb").write(out2)
