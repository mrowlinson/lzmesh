#!/usr/bin/env python3
# deep dive: ib dist, tiny blocks, outliers, MSB vs LSB
import os, glob, struct, math
D="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/padding"
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def u16le(b,o): return b[o]|(b[o+1]<<8)
def walk(enc):
    pos=0; n=len(enc); out=[]
    while pos<n:
        tag=enc[pos]
        if tag==0xFF: out.append(("END",pos)); break
        elif tag==0x00:
            ds=u32le(enc,pos+1); out.append(("RAW",pos,ds)); pos+=5+ds
        elif tag==0x01:
            ds=u32le(enc,pos+1); bo=u16le(enc,pos+5); fo=u16le(enc,pos+7)
            fp=pos+fo; flags=u16le(enc,fp); tc=u16le(enc,fp+2); lc=u16le(enc,fp+4); litc=u16le(enc,fp+6); dc=u16le(enc,fp+8)
            out.append(("COMP",pos,ds,bo,fo,flags,tc,lc,litc,dc)); pos+=fo+10
        else: break
    return out
def parse_lsb(enc,bpos,bo,fo,ib):
    rs=fo-bo; idx_sz=max(4,(7*ib+12)//8); pay=rs-idx_sz
    if rs<=idx_sz or pay<0: return None
    idx_off=bpos+bo+pay
    lanes=[]
    for i in range(7):
        boff=i*ib; byte_off=boff//8; bit_in=boff%8
        lo=idx_off+byte_off
        if lo+4>len(enc): return None
        v=u32le(enc,lo); lanes.append((v>>bit_in)&((1<<ib)-1))
    s=sum(lanes); l7=pay-s
    return (idx_sz,pay,lanes,l7)
def parse_msb(enc,bpos,bo,fo,ib):
    rs=fo-bo; idx_sz=max(4,(7*ib+12)//8); pay=rs-idx_sz
    if rs<=idx_sz or pay<0: return None
    idx_off=bpos+bo+pay
    idx_bytes=enc[idx_off:idx_off+idx_sz]
    lanes=[]
    for i in range(7):
        v=0
        for k in range(ib):
            bp=i*ib+k; by=bp//8; bi=7-(bp%8)
            if by>=idx_sz: return None
            v=(v<<1)|((idx_bytes[by]>>bi)&1)
        lanes.append(v)
    s=sum(lanes); l7=pay-s
    return (idx_sz,pay,lanes,l7)
encs=sorted(glob.glob(D+"/vec_*.enc"))
# ib histogram + tiny blocks + outliers
from collections import Counter
c=Counter()
print("=== ALL BLOCKS IB + FLAGS DETAIL ===")
for ef in encs:
    enc=open(ef,"rb").read()
    for b in walk(enc):
        if b[0]!="COMP": continue
        _,bpos,ds,bo,fo,flags,tc,lc,litc,dc=b
        rs=fo-bo
        if rs==0:
            print(f"{os.path.basename(ef)} blk@{bpos} EMPTY-BS ds={ds} flags={flags:04x} tc={tc} lc={lc} litc={litc} dc={dc}")
            continue
        fb=enc[bpos+fo-1]; ib=fb>>3; low3=fb&7
        c[ib]+=1
        r=parse_lsb(enc,bpos,bo,fo,ib)
        if r is None:
            print(f"{os.path.basename(ef)} blk@{bpos} LSB-FAIL ib={ib} fb={fb:02x} rs={rs}"); continue
        idx,pay,lanes,l7=r; mx=max(max(lanes),l7); exp=math.floor(math.log2(mx))+1 if mx>0 else -1
        modes=[flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
        H=sum(1 for m in modes if m==2)
        # msb
        rm=parse_msb(enc,bpos,bo,fo,ib)
        msb_plaus=False; msb_exp_match=False
        if rm:
            _,_,mlanes,ml7=rm; ms=sum(mlanes); msb_plaus=(ms<=pay and ml7>=0)
            if msb_plaus:
                mmx=max(max(mlanes),ml7)
                if mmx>0: msb_exp_match=(math.floor(math.log2(mmx))+1==ib)
        print(f"{os.path.basename(ef)} blk@{bpos} ib={ib} low3={low3} fb={fb:02x} rs={rs} idx={idx} pay={pay} max={mx} exp={exp} match={exp==ib} H={H} modes={modes} tc={tc} lc={lc} litc={litc} dc={dc} l0={lanes[0]} l7={l7} others={lanes[1:]} msb_plaus={msb_plaus} msb_exp={msb_exp_match} msb_lanes={(mlanes+[ml7]) if rm else None}")
print("IB-HIST",dict(sorted(c.items())))
# low3 distribution by ib
print("=== LOW3 BY IB ===")
from collections import defaultdict
d=defaultdict(Counter)
for ef in encs:
    enc=open(ef,"rb").read()
    for b in walk(enc):
        if b[0]!="COMP": continue
        _,bpos,ds,bo,fo,flags,tc,lc,litc,dc=b
        rs=fo-bo
        if rs==0: continue
        fb=enc[bpos+fo-1]; ib=fb>>3; low3=fb&7
        d[ib][low3]+=1
for ib in sorted(d):
    spare_len=max(4,(7*ib+12)//8)*8-5-7*ib
    print(f"ib={ib} spare_len={spare_len} low3dist={dict(d[ib])}")
# empty bitstream count
print("=== EMPTY BS ===")
ne=0
for ef in encs:
    enc=open(ef,"rb").read()
    for b in walk(enc):
        if b[0]=="COMP" and b[3]==b[4]: ne+=1; print(os.path.basename(ef),b)
print("empty_bs_blocks=",ne)
