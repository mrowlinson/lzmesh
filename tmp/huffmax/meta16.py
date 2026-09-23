#!/usr/bin/env python3
"""meta16.py — test 16x3-meta hypothesis vs 11x3 on Apple output.
Usage: meta16.py <encfile> <blkidx> <substream>
Parses header with 16 meta lengths, reports Kraft/validity.
"""
import struct, sys
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmax')
from hdrwalk import Lane, build_table, decode_one, kraft_sum, kraft1024
def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
path, want, wants = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
b=open(path,'rb').read()
pos=0; bi=0
while True:
    tag=b[pos]
    if tag==0xFF: sys.exit("END")
    if tag==0x00:
        ds=u32(b,pos+1); pos+=5+ds; bi+=1; continue
    if tag!=0x01: sys.exit("BADTAG")
    if bi==want: break
    fo=u16(b,pos+7); pos+=fo+10; bi+=1
ds=u32(b,pos+1); bo=u16(b,pos+5); fo=u16(b,pos+7)
flags=u16(b,pos+fo)
modes=[(flags>>(3*i))&7 for i in range(4)]
rs=fo-bo; last=b[pos+fo-1]; ib=last>>3
isize=max(4,(7*ib+12)//8); ps=rs-isize; base=pos+bo
lens=[]
for i in range(7):
    bit=i*ib; byte=ps+bit//8
    w=struct.unpack_from('<I',b[base+byte:base+byte+4])[0]
    lens.append((w>>(bit%8))&((1<<ib)-1))
lens.append(ps-sum(lens))
payload=b[base:base+ps]
lanes=[]; off=0
for L in lens:
    # pad 8 zero bytes for peek look-ahead (decoder S3.4.a allows 8-byte over-read)
    lanes.append(Lane(payload[off:off+L]+b'\x00'*8)); off+=L
# advance past earlier HUFF substreams with 11x3 model to reach target
def walk_sub(si, nmeta):
    meta=[lanes[0].get(3) for _ in range(nmeta)]
    gbits=lanes[0].get(32)
    mtab,mmax,_,_=build_table(meta)
    used=8*bin(gbits).count('1')
    lds=[decode_one(lanes[i%8],mtab,mmax) for i in range(used)]
    return meta,gbits,lds,mmax
counts=[u16(b,pos+fo+6),u16(b,pos+fo+2),u16(b,pos+fo+4),u16(b,pos+fo+8)]
# walk subs before target with 11
for si in range(wants):
    if modes[si]!=2: continue
    meta,gbits,lds,mmax=walk_sub(si,11)
    full=[0]*256; it=iter(lds)
    for g in range(32):
        if (gbits>>g)&1:
            for k in range(8): full[8*g+k]=next(it)
    mt,mm,_,_=build_table(full)
    for i in range(counts[si]): decode_one(lanes[i%8],mt,mm)
print(f"reached sub{wants} modes={modes} counts={counts}")
print(f"lane_bitpos={[l.pos for l in lanes]}")
# now try 11 vs 16
for nmeta in (11,16):
    # snapshot positions
    saved=[l.pos for l in lanes]
    try:
        meta=[lanes[0].get(3) for _ in range(nmeta)]
        gbits=lanes[0].get(32)
        mk=kraft_sum(meta)
        print(f"--- nmeta={nmeta} meta={meta} max={max(meta)} Kraft={mk}==1?{mk==1} k1024={kraft1024(meta) if max(meta)<=10 else 'N/Agt10'}")
        print(f"    bitmap=0x{gbits:08x} pop={bin(gbits).count('1')}")
        if gbits==0: print("    bitmap zero"); continue
        mtab,mmax,_,mcount=build_table(meta)
        used=8*bin(gbits).count('1')
        print(f"    mmax={mmax} used={used}")
        lds=[decode_one(lanes[i%8],mtab,mmax) for i in range(used)]
        print(f"    decoded {len(lds)} vals min={min(lds)} max={max(lds)} distinct={sorted(set(lds))}")
        full=[0]*256; it=iter(lds)
        for g in range(32):
            if (gbits>>g)&1:
                for k in range(8): full[8*g+k]=next(it)
        K=kraft_sum(full)
        print(f"    main max={max(full)} Kraft={K}==1?{K==1} nz={sum(1 for x in full if x)}")
    except Exception as e:
        print(f"--- nmeta={nmeta} FAIL {e}")
    finally:
        for l,s in zip(lanes,saved): l.pos=s
