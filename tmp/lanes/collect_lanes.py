#!/usr/bin/env python3
"""Collect lane stats across all .lz; test alternative index hypotheses."""
import glob, struct

def u16le(b,o): return b[o]|(b[o+1]<<8)
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)

def fields_lsb(region, ps, ib, n=7):
    out=[]
    for i in range(n):
        v=0
        for bit in range(ib):
            bp=i*ib+bit; byte=ps+bp//8
            if byte>=len(region): return None
            v |= (((region[byte]>>(bp%8))&1)<<bit)
        out.append(v)
    return out

def fields_msb(region, ps, ib, n=7):
    # alternative: MSB-first: first bit is high bit
    out=[]
    for i in range(n):
        v=0
        for bit in range(ib):
            bp=i*ib+bit; byte=ps+bp//8
            if byte>=len(region): return None
            v=(v<<1)|((region[byte]>>(7-(bp%8)))&1)  # MSB-first within byte? one variant
        out.append(v)
    return out

for path in sorted(glob.glob("c_*.lz"))+sorted(glob.glob("t16m.lz")):
    b=open(path,'rb').read(); e=len(b); pos=0; blk=0
    while pos<e:
        tag=b[pos]
        if tag==0xFF: break
        if tag==0x00:
            pos+=5+u32le(b,pos+1); blk+=1; continue
        if tag!=0x01:
            print(f"{path} BADTAG"); break
        ds=u32le(b,pos+1); bo=u16le(b,pos+5); fo=u16le(b,pos+7)
        fpos=pos+fo; flags=u16le(b,fpos)
        ml=flags&7; mt=(flags>>3)&7; mlen=(flags>>6)&7; md=(flags>>9)&7
        region=b[pos+bo:pos+fo]
        rs=len(region)
        if rs>0:
            last=region[-1]; ib=last>>3
            idxs=max(4,(7*ib+12)//8)
            ps=rs-idxs
            f=fields_lsb(region,ps,ib)
            s=sum(f) if f else -1
            l7=ps-s if f else -1
            lanes=(f+[l7]) if f else []
            # balance: max-min, ratio
            bal=(max(lanes)-min(lanes)) if lanes and l7>=0 else -1
            # pred ib from max lane
            mx=max(lanes) if lanes and l7>=0 else 0
            pred=mx.bit_length() if mx>0 else -1
            # low3 distribution
            # alternative: index_bits = last & 0x1F? or last byte full?
            print(f"{path} b{blk} rs={rs} last=0x{last:02x} ib={ib} idx={idxs} ps={ps} lanes={lanes} bal={bal} pred={pred} match={pred==ib} low3={last&7} modes={ml}{mt}{mlen}{md}")
            # test MSB alt on first block of each file only to save space
            if blk==0:
                fm=fields_msb(region,ps,ib)
                sm=sum(fm) if fm else -1
                print(f"  MSB-alt fields={fm} sum={sm} ps={ps} plausible={0<=sm<=ps}")
        else:
            print(f"{path} b{blk} EMPTY modes={ml}{mt}{mlen}{md}")
        pos+=fo+10; blk+=1
