#!/usr/bin/env python3
"""run_mutations.py — execute M1..M11 mutation battery, record verdicts.
All files under scratch. No LZMESH-repo reads.
"""
import os, sys, struct
sys.path.insert(0, '/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmax')
from mutate import Block, find_block, decode_file
from hdrwalk import build_table, decode_one, kraft_sum
from hdrwalk import Lane
from fractions import Fraction

SCRATCH='/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffmax'
MUT=f'{SCRATCH}/mut'
os.makedirs(MUT, exist_ok=True)

SRC=f'{SCRATCH}/corp/a32_60k.bin.lzmesh'   # blk0 sub0 uniform, sub3 varied
SRC_BITS=open(SRC,'rb').read()

def hdr_bitpos(data, blkidx, subidx):
    """Compute (lane_bitpos_at_header_start) for subidx by walking prior HUFF subs."""
    pos=find_block(data, blkidx)
    b=Block(data, pos)
    # build Lane mirrors with bitpos
    lanes=[]
    off=0
    payload=bytes(data[b.base:b.base+b.ps])
    for L in b.lens:
        lanes.append(Lane(payload[off:off+L]+b'\x00'*8)); off+=L
    for si in range(subidx):
        if b.modes[si]!=2: continue
        meta=[lanes[0].get(3) for _ in range(11)]
        gbits=lanes[0].get(32)
        mtab,mmax,_,_=build_table(meta)
        used=8*bin(gbits).count('1')
        lds=[decode_one(lanes[i%8],mtab,mmax) for i in range(used)]
        full=[0]*256; it=iter(lds)
        for g in range(32):
            if (gbits>>g)&1:
                for k in range(8): full[8*g+k]=next(it)
        mt,mm,_,_=build_table(full)
        for i in range(b.counts[si]): decode_one(lanes[i%8],mt,mm)
    return b, [l.pos for l in lanes]

def report(tag, path, expect):
    ret,out,err=decode_file(path)
    orig_len=60000  # a32 input len
    extra=""
    if ret>0:
        try:
            ob=open(out,'rb').read()
            orig=open(f'{SCRATCH}/corp/a32_60k.bin','rb').read()
            extra=f" match_orig={ob==orig} outlen={len(ob)}"
        except Exception as e: extra=f" out-read-fail:{e}"
    print(f"{tag}: dec_ret={ret} expect={expect}{extra} :: {err}")
    return ret

print("== M1 baseline ==")
report("M1-baseline", SRC, "60000 accept")

# M3: sub0 uniform, flip first length bit 1->0 (len5->0, Kraft 31/32 under)
print("== M3 main-Kraft-break under (5->0) ==")
d=bytearray(SRC_BITS); pos=find_block(d,0); bl=Block(d,pos)
# verify preconditions
m0=[bl.getbits(0,i*3,3) for i in range(11)]
bm=bl.getbits(0,33,32)
print(f"  pre meta={m0} bitmap=0x{bm:08x}")
assert m0==[1,0,0,0,0,1,0,0,0,0,0] and bm==0x0f, "precondition"
assert bl.getbit(0,65)==1, "first length bit"
bl.flipbit(0,65)  # 1->0
p=f'{MUT}/M3_len5to0.lzmesh'; bl.save(p)
print(f"  post bit(0,65)={Block(bytearray(open(p,'rb').read()),pos).getbit(0,65)} (expect 0)")
report("M3-under", p, "0 reject")

# M5: meta Kraft break (meta0 1->0, single-symbol meta Kraft 1/2)
print("== M5 meta-Kraft-break (meta0 1->0) ==")
d=bytearray(SRC_BITS); pos=find_block(d,0); bl=Block(d,pos)
assert bl.getbits(0,0,3)==1
bl.setbits(0,0,3,0)
p=f'{MUT}/M5_meta0to0.lzmesh'; bl.save(p)
report("M5-metaKraft", p, "0 reject")

# M6: meta naive 6 (meta7 0->6, Kraft over 1+1/64)
print("== M6 meta-naive-6 (meta7 0->6, Kraft over) ==")
d=bytearray(SRC_BITS); pos=find_block(d,0); bl=Block(d,pos)
assert bl.getbits(0,7*3,3)==0
bl.setbits(0,7*3,3,6)
p=f'{MUT}/M6_meta7to6.lzmesh'; bl.save(p)
report("M6-meta6break", p, "0 reject")

# M7: meta 6 Kraft-preserving + 32 flips
print("== M7 meta-6 Kraft-valid + re-encode ==")
M1=[2,4,5,6,6,1,6,6,5,4,0]
ks=sum(Fraction(1,1<<L) for L in M1 if L)
print(f"  M1={M1} Kraft={ks}==1?{ks==1} max={max(M1)}")
assert ks==1 and max(M1)==6
d=bytearray(SRC_BITS); pos=find_block(d,0); bl=Block(d,pos)
for i,v in enumerate(M1):
    bl.setbits(0,i*3,3,v)
# flip 32 length bits (symbol i from lane i%8; lane0 base 65, others base 0)
# need per-lane length-bit positions: lane L holds symbols i with i%8==L, k-th such at base+k*1bit (old codelen 1)
for i in range(32):
    li=i%8
    kth=i//8  # 0..3
    base=65 if li==0 else 0
    bp=base+kth
    assert bl.getbit(li,bp)==1, f"pre bit ({li},{bp})"
    bl.flipbit(li,bp)  # 1->0 (new code for 5 is `0`)
p=f'{MUT}/M7_meta6valid.lzmesh'; bl.save(p)
# verify post
d2=bytearray(open(p,'rb').read()); bl2=Block(d2,pos)
print(f"  post meta={[bl2.getbits(0,i*3,3) for i in range(11)]} bit(0,65)={bl2.getbit(0,65)}")
report("M7-meta6valid", p, "60000 accept iff meta6 allowed")

# M8: meta 7 Kraft-preserving + 32 flips
print("== M8 meta-7 Kraft-valid + re-encode ==")
M2=[2,3,4,5,6,1,0,7,7,0,0]
ks2=sum(Fraction(1,1<<L) for L in M2 if L)
print(f"  M2={M2} Kraft={ks2}==1?{ks2==1} max={max(M2)}")
assert ks2==1 and max(M2)==7
d=bytearray(SRC_BITS); pos=find_block(d,0); bl=Block(d,pos)
for i,v in enumerate(M2):
    bl.setbits(0,i*3,3,v)
for i in range(32):
    li=i%8; kth=i//8; base=65 if li==0 else 0; bp=base+kth
    assert bl.getbit(li,bp)==1
    bl.flipbit(li,bp)
p=f'{MUT}/M8_meta7valid.lzmesh'; bl.save(p)
report("M8-meta7valid", p, "60000 accept iff meta7 allowed")

# M10: bitmap zero
print("== M10 bitmap-zero ==")
d=bytearray(SRC_BITS); pos=find_block(d,0); bl=Block(d,pos)
bl.setbits(0,33,32,0)
p=f'{MUT}/M10_bitmap0.lzmesh'; bl.save(p)
report("M10-bitmap0", p, "0 reject")

# M11: control symbol-data flip (lane0 bit 200, inside literal symbols)
print("== M11 control symbol flip ==")
d=bytearray(SRC_BITS); pos=find_block(d,0); bl=Block(d,pos)
# bit 200 in lane0: after header(65)+4 length bits=69, so bit200 is symbol data (5-bit codes)
pre=bl.getbit(0,200)
bl.flipbit(0,200)
p=f'{MUT}/M11_symflip.lzmesh'; bl.save(p)
print(f"  flipped (0,200) {pre}->{1-pre}")
report("M11-symflip", p, "0 or 60000-corrupt (pipeline check)")

# M4: varied sub3 first-length-bit flip
print("== M4 varied-sub3 length flip ==")
d=bytearray(SRC_BITS)
b,posv=hdr_bitpos(d,0,3)
print(f"  sub3 hdr bitpos={posv} modes={b.modes}")
# header: meta 33 + bitmap 32 from lane0 at posv[0]
# lengths start: lane0 at posv[0]+65, others at posv[i]
# flip first length symbol (i=0, lane0)
d=bytearray(SRC_BITS); pos=find_block(d,0); bl=Block(d,pos)
bp0=posv[0]+65
pre=bl.getbit(0,bp0)
bl.flipbit(0,bp0)
p=f'{MUT}/M4_sub3flip.lzmesh'; bl.save(p)
print(f"  flipped (0,{bp0}) {pre}->{1-pre}")
report("M4-sub3flip", p, "0 reject")
print("done")
