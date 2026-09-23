#!/usr/bin/env python3
"""Blind index search: without assuming formula, find (ps,ib) giving balanced lanes + last-byte agreement."""
import glob

def u16le(b,o): return b[o]|(b[o+1]<<8)
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)

def lsb7(region, ps, ib):
    f=[]
    for i in range(7):
        v=0
        for bit in range(ib):
            bp=i*ib+bit; byte=ps+bp//8
            if byte>=len(region): return None
            v |= (((region[byte]>>(bp%8))&1)<<bit)
        f.append(v)
    return f

def blind(region):
    rs=len(region); last=region[-1]
    cands=[]
    for idx in range(1, min(40, rs)):
        ps=rs-idx
        for ib in range(1, 24):
            if 7*ib > idx*8: continue  # fields must fit
            f=lsb7(region,ps,ib)
            if f is None: continue
            s=sum(f); l7=ps-s
            if l7<0: continue
            lanes=f+[l7]
            mx=max(lanes)
            if mx==0: continue
            pred=mx.bit_length()
            bal=max(lanes)-min(lanes)
            # balance threshold: within 10% of mean or 100 bytes?
            mean=sum(lanes)/8
            if mean==0: continue
            if bal/mean > 0.25 and bal>120: continue
            if pred!=ib: continue
            # last-byte top5 agreement?
            if (last>>3)!=ib: continue
            cands.append((idx,ib,ps,lanes,bal))
    return cands

for path in ["c_code200k.lz","c_alpha002_100k.lz","c_json200k.lz","c_period16_100k.lz","c_lorem500k.lz"]:
    b=open(path,'rb').read(); e=len(b); pos=0; blk=0
    while pos<e:
        tag=b[pos]
        if tag==0xFF: break
        if tag==0x00: pos+=5+u32le(b,pos+1); blk+=1; continue
        ds=u32le(b,pos+1); bo=u16le(b,pos+5); fo=u16le(b,pos+7)
        region=b[pos+bo:pos+fo]
        if len(region)>0 and blk==0:
            c=blind(region)
            print(f"{path} rs={len(region)} last=0x{region[-1]:02x}: {len(c)} blind candidates")
            for idx,ib,ps,lanes,bal in c[:6]:
                print(f"  idx={idx} ib={ib} ps={ps} lanes={lanes} bal={bal}")
            # also check formula prediction
            ib0=region[-1]>>3; f0=max(4,(7*ib0+12)//8)
            print(f"  formula: ib={ib0} idx={f0}")
            break
        pos+=fo+10; blk+=1
