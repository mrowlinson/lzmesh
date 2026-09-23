#!/usr/bin/env python3
"""Survey every Huffman header + table across all .lz: meta Kraft, bitmap, maxlen, groups."""
import glob, sys
sys.path.insert(0,'.')
from huff_decode import Lanes, decode_huff_substream, u16le, u32le
from fractions import Fraction
from collections import Counter

files=sorted(glob.glob("c_*.lz")+glob.glob("sweep_*.lz")+glob.glob("h_*.lz")+glob.glob("h7_*.lz")+glob.glob("h23_*.lz")+["t16m.lz"])
n_headers=0; meta_max=Counter(); degen=0; tbl_max=Counter(); tbl_nz=[]
popcounts=Counter(); bitmaps_zero=0; kraft_fail=0
meta_sum10_bad=0; tbl_sum10_bad=0
group_demo=[]
for path in files:
    enc=open(path,'rb').read(); e=len(enc); pos=0; blk=0
    while pos<e:
        tag=enc[pos]
        if tag==0xFF: break
        if tag==0x00: pos+=5+u32le(enc,pos+1); blk+=1; continue
        ds=u32le(enc,pos+1); bo=u16le(enc,pos+5); fo=u16le(enc,pos+7)
        fpos=pos+fo
        flags=u16le(enc,fpos); tc=u16le(enc,fpos+2); lc=u16le(enc,fpos+4); litc=u16le(enc,fpos+6); dc=u16le(enc,fpos+8)
        modes=(flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7)
        counts=(litc,tc,lc,dc)
        region=enc[pos+bo:pos+fo]
        if len(region)==0:
            pos+=fo+10; blk+=1; continue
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
        L=Lanes(lanebytes)
        for m,cnt,name in zip(modes,counts,("L","T","N","D")):
            if m!=2: continue
            try:
                syms,meta,bm,lens=decode_huff_substream(L,cnt,f"{path}b{blk}{name}",verbose=False)
            except Exception as ex:
                print(f"HDR-FAIL {path} b{blk} {name}: {ex}")
                kraft_fail+=1
                break
            n_headers+=1
            meta_max[max(meta)]+=1
            if sorted([x for x in meta if x])==[1,1]: degen+=1
            tbl_max[max(lens)]+=1
            tbl_nz.append(sum(1 for x in lens if x))
            popcounts[bin(bm).count('1')]+=1
            if bm==0: bitmaps_zero+=1
            s10=sum(1<<(10-x) for x in meta if x)
            if s10!=1024: meta_sum10_bad+=1
            s102=sum(1<<(10-x) for x in lens if x)
            if s102!=1024: tbl_sum10_bad+=1
            if len(group_demo)<4 and name=="L" and bin(bm).count('1')<=2:
                groups=[g for g in range(32) if (bm>>g)&1]
                symrange=[(8*g,8*g+7) for g in groups]
                used_syms=sorted(set(syms))
                group_demo.append((path,blk,f"0x{bm:08x}",groups,symrange,used_syms[:12],len(syms)))
        pos+=fo+10; blk+=1

print(f"headers={n_headers} kraft_fail={kraft_fail} meta_sum10_bad={meta_sum10_bad} tbl_sum10_bad={tbl_sum10_bad} bitmap_zero={bitmaps_zero}")
print(f"meta_max dist: {dict(sorted(meta_max.items()))}")
print(f"degenerate-2symbol meta (S3.8.d): {degen}/{n_headers}")
print(f"table_max dist: {dict(sorted(tbl_max.items()))}")
print(f"table_nz min={min(tbl_nz)} max={max(tbl_nz)}")
print(f"bitmap popcount dist: {dict(sorted(popcounts.items()))}")
print("group demos (path blk bitmap groups ranges sample_syms count):")
for d in group_demo: print(f"  {d}")
