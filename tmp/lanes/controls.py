#!/usr/bin/env python3
"""Controls: (a) wrong substream order must fail; (b) byte re-alignment must fail/overrun.
Proves order + continuity are load-bearing, not coincidental."""
import sys
sys.path.insert(0,'.')
from huff_decode import Lanes, decode_huff_substream, build_table, u16le, u32le

def load_block(path, blkidx=0):
    enc=open(path,'rb').read(); pos=0; blk=0
    while True:
        tag=enc[pos]
        if tag==0xFF: raise ValueError("blk not found")
        if tag==0x00: pos+=5+u32le(enc,pos+1); blk+=1; continue
        ds=u32le(enc,pos+1); bo=u16le(enc,pos+5); fo=u16le(enc,pos+7)
        if blk==blkidx:
            fpos=pos+fo
            flags=u16le(enc,fpos); tc=u16le(enc,fpos+2); lc=u16le(enc,fpos+4); litc=u16le(enc,fpos+6); dc=u16le(enc,fpos+8)
            ml,mt,mlen,md=flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7
            region=enc[pos+bo:pos+fo]
            ib=region[-1]>>3; idxs=max(4,(7*ib+12)//8); ps=len(region)-idxs
            fields=[]
            for i in range(7):
                v=0
                for bit in range(ib):
                    bp=i*ib+bit
                    v |= (((region[ps+bp//8]>>(bp%8))&1)<<bit)
                fields.append(v)
            starts=[0]
            for v in fields: starts.append(starts[-1]+v)
            lanebytes=[]
            for i in range(8):
                s=starts[i]; en=starts[i+1] if i<7 else ps
                lanebytes.append(bytes(region[s:en]))
            return dict(ds=ds,modes=(ml,mt,mlen,md),counts=(litc,tc,lc,dc),lanes=lanebytes)
        pos+=fo+10; blk+=1

# use a 4-HUFFMAN block: c_alpha002 b0
B=load_block("c_alpha002_100k.lz",0)
print(f"modes={B['modes']} counts L/T/N/D={B['counts']} lanebytes={[len(x) for x in B['lanes']]}")

# (a) correct order
try:
    L=Lanes([bytes(x) for x in B['lanes']])
    litc,tc,lc,dc=B['counts']
    decode_huff_substream(L,litc,"L",verbose=False)
    decode_huff_substream(L,tc,"T",verbose=False)
    decode_huff_substream(L,lc,"N",verbose=False)
    decode_huff_substream(L,dc,"D",verbose=False)
    print(f"(a) correct order L/T/N/D: OK pos={L.pos}")
except Exception as ex:
    print(f"(a) correct order: FAIL {ex}")

# (a2) swapped order T first
try:
    L=Lanes([bytes(x) for x in B['lanes']])
    decode_huff_substream(L,tc,"T-first",verbose=False)
    decode_huff_substream(L,litc,"L-second",verbose=False)
    print(f"(a2) swapped T/L order: UNEXPECTED-OK pos={L.pos}")
except Exception as ex:
    print(f"(a2) swapped T/L order: FAILS as expected: {ex}")

# (a3) fully reversed order D/N/T/L (all four, so 2nd header mispositions)
try:
    L=Lanes([bytes(x) for x in B['lanes']])
    decode_huff_substream(L,dc,"D",verbose=False)
    decode_huff_substream(L,lc,"N",verbose=False)
    decode_huff_substream(L,tc,"T",verbose=False)
    decode_huff_substream(L,litc,"L",verbose=False)
    print(f"(a3) reversed D/N/T/L: UNEXPECTED-OK pos={L.pos}")
except Exception as ex:
    print(f"(a3) reversed D/N/T/L: FAILS as expected: {ex}")

# (b) re-alignment: round each lane pos up to byte after each substream
try:
    L=Lanes([bytes(x) for x in B['lanes']])
    for cnt,name in [(litc,"L"),(tc,"T"),(lc,"N"),(dc,"D")]:
        decode_huff_substream(L,cnt,name,verbose=False)
        L.pos=[(p+7)//8*8 for p in L.pos]
    print(f"(b) byte-realign after each substream: UNEXPECTED-OK pos={L.pos}")
except Exception as ex:
    print(f"(b) byte-realign: FAILS as expected: {ex}")

# (b2) quantify waste re-alignment would cause on h_skew250 (exact-fit block)
B2=load_block("h_skew250.lz",0)
L=Lanes([bytes(x) for x in B2['lanes']])
litc2,tc2,lc2,dc2=B2['counts']
# only literals HUFFMAN; decode it, then show suffix pass start positions
syms,_,_,_=decode_huff_substream(L,litc2,"L",verbose=False)
print(f"(b2) h_skew250 after literals: pos={L.pos} caps={[len(x)*8 for x in B2['lanes']]}")
aligned=[(p+7)//8*8 for p in L.pos]
waste=sum(a-p for a,p in zip(aligned,L.pos))
print(f"     aligned would be {aligned}, waste={waste} bits; suffix needs 22 bits in lanes with {sum(len(x)*8 for x in B2['lanes'])-sum(L.pos)} bits free vs {sum(len(x)*8 for x in B2['lanes'])-sum(aligned)} if aligned")
