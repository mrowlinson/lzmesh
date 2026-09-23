#!/usr/bin/env python3
"""survey.py — survey meta/main max lengths across all HUFF blocks.
Usage: survey.py <encfile>...
Reports per-substream meta max, main max, Kraft, counts.
"""
import struct, sys, glob
from fractions import Fraction
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmax')
from hdrwalk import Lane, build_table, decode_one, kraft_sum, kraft1024, revbits
def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)

def survey_file(path):
    b=open(path,'rb').read()
    pos=0; bi=0
    results=[]
    while True:
        if pos>=len(b): break
        tag=b[pos]
        if tag==0xFF: break
        if tag==0x00:
            ds=u32(b,pos+1); pos+=5+ds; bi+=1; continue
        if tag!=0x01: break
        ds=u32(b,pos+1); bo=u16(b,pos+5); fo=u16(b,pos+7)
        flags=u16(b,pos+fo); tc=u16(b,pos+fo+2); lc=u16(b,pos+fo+4)
        litc=u16(b,pos+fo+6); dc=u16(b,pos+fo+8)
        modes=[(flags>>(3*i))&7 for i in range(4)]
        counts=[litc,tc,lc,dc]
        rs=fo-bo
        if rs>0 and 2 in modes:
            last=b[pos+fo-1]; ib=last>>3
            isize=max(4,(7*ib+12)//8); ps=rs-isize
            base=pos+bo
            lens=[]
            for i in range(7):
                bit=i*ib; byte=ps+bit//8
                buf=b[base+byte:base+byte+4]
                if len(buf)<4: buf+=b'\x00'*(4-len(buf))
                w=struct.unpack_from('<I',buf,0)[0]
                lens.append((w>>(bit%8))&((1<<ib)-1))
            lens.append(ps-sum(lens))
            payload=b[base:base+ps]
            lanes=[]; off=0
            for L in lens:
                lanes.append(Lane(payload[off:off+L])); off+=L
            for si in range(4):
                if modes[si]!=2: continue
                cnt=counts[si]
                try:
                    meta=[lanes[0].get(3) for _ in range(11)]
                    gbits=lanes[0].get(32)
                    if gbits==0: results.append((path,bi,si,'bitmap0')); continue
                    mtab,mmax,_,_=build_table(meta)
                    mk=kraft_sum(meta)
                    used=8*bin(gbits).count('1')
                    lds=[decode_one(lanes[i%8],mtab,mmax) for i in range(used)]
                    full=[0]*256; it=iter(lds)
                    for g in range(32):
                        if (gbits>>g)&1:
                            for k in range(8): full[8*g+k]=next(it)
                    K=kraft_sum(full); k1=kraft1024(full)
                    maintab,mainmax,_,_=build_table(full)
                    for i in range(cnt):
                        decode_one(lanes[i%8],maintab,mainmax)
                    results.append((path,bi,si,f"meta_max={max(meta)} meta={meta} main_max={max(full)} K={K==1} k1024={k1} nz={sum(1 for x in full if x)} cnt={cnt}"))
                except Exception as e:
                    results.append((path,bi,si,f"FAIL {e}"))
        fo2=u16(b,pos+7); pos+=fo2+10; bi+=1
        if bi>50: break
    return results

if __name__=='__main__':
    for pat in sys.argv[1:]:
        for f in sorted(glob.glob(pat)):
            for r in survey_file(f):
                print(r)
