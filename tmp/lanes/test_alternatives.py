#!/usr/bin/env python3
"""Test lane-index alternatives: 8-field, byte-aligned, low5, first-byte."""
import glob

def u16le(b,o): return b[o]|(b[o+1]<<8)
def u32le(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)

def lsb_fields(region, ps, ib, n):
    out=[]
    for i in range(n):
        v=0
        for bit in range(ib):
            bp=i*ib+bit; byte=ps+bp//8
            if byte>=len(region): return None
            v |= (((region[byte]>>(bp%8))&1)<<bit)
        out.append(v)
    return out

# pick 3 representative blocks: small (code200k), medium (alpha002 b0), large (json b3)
targets=[("c_code200k.lz",0),("c_alpha002_100k.lz",0),("c_json200k.lz",3),("c_period16_100k.lz",0)]
for path, want in targets:
    b=open(path,'rb').read(); e=len(b); pos=0; blk=0
    while True:
        tag=b[pos]
        if tag==0xFF: break
        if tag==0x00: pos+=5+u32le(b,pos+1); blk+=1; continue
        ds=u32le(b,pos+1); bo=u16le(b,pos+5); fo=u16le(b,pos+7)
        if blk==want:
            region=b[pos+bo:pos+fo]; rs=len(region)
            last=region[-1]
            print(f"== {path} b{blk} rs={rs} last=0x{last:02x}")
            for cand_name, ib in [("top5(last>>3)",last>>3),("low5(last&31)",last&31),("full(last)",last),("top5(first-idx-byte)",None)]:
                if ib is None:
                    # first index byte hypothesis: need ps first; use top5 hypothesis ps
                    ib0=last>>3; idx0=max(4,(7*ib0+12)//8); ps0=rs-idx0
                    ib = region[ps0]>>3
                    cand_name=f"top5(idx[0]=0x{region[ps0]:02x})"
                idxs=max(4,(7*ib+12)//8) if 0<=ib<=40 else -1
                ps=rs-idxs if idxs>0 else -1
                if ps is not None and ps>0 and ib>0 and ib<=32:
                    f=lsb_fields(region,ps,ib,7)
                    if f is None: print(f"  {cand_name}: ib={ib} idx={idxs} ps={ps} OVERRUN"); continue
                    s=sum(f); l7=ps-s
                    lanes=f+[l7]
                    ok = l7>=0 and all(x<=ps for x in [0]+[sum(f[:i+1]) for i in range(7)])
                    mx=max(lanes) if l7>=0 else -1
                    pred=mx.bit_length() if mx>0 else -1
                    print(f"  {cand_name}: ib={ib} idx={idxs} lanes={lanes} l7={l7} ok={ok} pred={pred} predmatch={pred==ib}")
                else:
                    print(f"  {cand_name}: ib={ib} idx={idxs} INVALID")
            # 8-field hypothesis with top5 ib
            ib0=last>>3; idx0=max(4,(7*ib0+12)//8); ps0=rs-idx0
            f8=lsb_fields(region,ps0,ib0,8)
            if f8 is not None:
                s8=sum(f8)
                print(f"  8-field LSB: fields={f8} sum={s8} ps={ps0} over={s8>ps0} (8th field would be lane7={f8[7]} vs implicit {ps0-sum(f8[:7])})")
                # 8-field would need 8*ib bits; check fit
                print(f"    8*ib={8*ib0} cap={idx0*8} fits_8_plus_5={8*ib0+5<=idx0*8}")
            # byte-aligned hypothesis: 7*u16le?
            if rs>=ps0+14:
                import struct
                f16=list(struct.unpack_from('<7H',region,ps0))
                print(f"  7xu16le-aligned: {f16} sum={sum(f16)} ps={ps0} plausible={sum(f16)<=ps0}")
            print(f"  index bytes hex: {region[ps0:].hex(' ')}")
            break
        pos+=fo+10; blk+=1
