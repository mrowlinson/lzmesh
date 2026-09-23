#!/usr/bin/env python3
"""dumpbits.py — dump lane bit streams for header forensics.
Usage: dumpbits.py <encfile> <blkidx>
Dumps lane0 first bytes hex + bit-level header fields under both hypotheses.
"""
import struct, sys
def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)

path=sys.argv[1]; want=int(sys.argv[2]) if len(sys.argv)>2 else 0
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
print(f"blk{want} pos={pos} ds={ds} bo={bo} fo={fo}")
rs=fo-bo; last=b[pos+fo-1]; ib=last>>3
isize=max(4,(7*ib+12)//8); ps=rs-isize
base=pos+bo
print(f"rs={rs} ib={ib} isize={isize} ps={ps} base={base}")
lens=[]
for i in range(7):
    bit=i*ib; byte=ps+bit//8
    w=struct.unpack_from('<I',b[base+byte:base+byte+4])[0]
    lens.append((w>>(bit%8))&((1<<ib)-1))
lens.append(ps-sum(lens))
print("lens",lens)
off=0
laneb=[]
for L in lens:
    laneb.append(b[base+off:base+off+L]); off+=L
for i,LB in enumerate(laneb):
    print(f"lane{i} len={len(LB)} first16={LB[:16].hex(' ')}")
# lane0 bit walk: show first 128 bits as LSB-first values
l0=laneb[0]
def bits(bytearr, start, n):
    v=0
    for i in range(n):
        p=start+i; v|=((bytearr[p//8]>>(p%8))&1)<<i
    return v
print("--- lane0 LSB-first field hypotheses ---")
print("bytes0-8:", l0[:9].hex(' '))
# hypothesis H1 (spec): 11x3 meta + 32 bitmap
p=0
ml=[bits(l0,p+i*3,3) for i in range(11)]
print("H1 meta11x3:", ml)
p+=33
bm=bits(l0,p,32)
print(f"H1 bitmap32=0x{bm:08x} pop={bin(bm).count('1')}")
p+=32
print(f"H1 next bits (length codes start) bitpos={p} next32=0x{bits(l0,p,32):08x} next64lsb={bits(l0,p,64):016x}")
# show next bytes raw
print("lane0 bytes 8..24:", l0[8:24].hex(' '))
# hypothesis H2 (raw 4-bit lengths): after meta+bitmap, lengths are raw 4-bit?
# same prefix, then used=32 lengths x4 bits from lane0 only? or round-robin?
# show what raw nibbles would be if read LSB-first 4b each from lane0
print("--- H2 raw-nibble hypothesis: 32 nibbles from lane0 only ---")
nibs=[bits(l0,p+i*4,4) for i in range(32)]
print("nibbles:", nibs)
from fractions import Fraction
def kraft(ls): return sum(Fraction(1,1<<L) for L in ls if L)
# scatter H2 nibbles into groups 0..3 (bitmap 0x0f)
full=[0]*256
for g in range(4):
    for k in range(8):
        full[8*g+k]=nibs[g*8+k]
def k1024safe(ls):
    s=0
    for L in ls:
        if L:
            if L<=10: s+=(1<<(10-L))
            else: s+=Fraction(1,1<<(L-10))
    return s
print("H2 scattered max=",max(full),"kraft=",kraft(full),"k1024=",k1024safe(full))
print("H2 hist:", sorted(__import__('collections').Counter(full).items()))
# H3: raw nibbles round-robin across 8 lanes (4 bits per lane per symbol? or 4 bits total per symbol from assigned lane?)
# Each symbol i from lane i%8, 4 bits from that lane at its current pos (0 for lanes1..7, p for lane0)
print("--- H3 raw nibble round-robin ---")
# lane bitpos: lane0 at p, others at 0
lpos=[p,0,0,0,0,0,0,0]
nibs3=[]
for i in range(32):
    li=i%8
    nibs3.append(bits(laneb[li],lpos[li],4))
    lpos[li]+=4
print("nibbles3:", nibs3)
full3=[0]*256
for g in range(4):
    for k in range(8):
        full3[8*g+k]=nibs3[g*8+k]
print("H3 max=",max(full3),"kraft=",kraft(full3),"k1024=",k1024safe(full3))
print("H3 hist:", sorted(__import__('collections').Counter(full3).items()))
# H4: show actual Huffman-code bits consumed in H1 successful decode: meta codes for 32 syms all value 5
# meta table: symbols 0(len1,code0),5(len1,code1). codes bit-reversed same (1 bit).
# So each length symbol should be 1 bit: 1 for value5. Check lane bits at those positions.
print("--- H1 verification: expected 1-bit codes ---")
# lane0 pos p, others 0; each of 32 syms consumes 1 bit from lane i%8
ok=True
for i in range(32):
    li=i%8
    # bitpos for lane li: lane0 p + (number of prior syms assigned to lane0), else count
    cnt_before = len([j for j in range(i) if j%8==li])
    bp = (p if li==0 else 0) + cnt_before
    bitval = bits(laneb[li],bp,1)
    if bitval!=1:
        print(f"  sym{i} lane{li} bitpos{bp} bit={bitval} EXPECT 1 MISMATCH")
        ok=False
        break
if ok: print("  all 32 length-code bits are 1 (code for value 5) — H1 CONFIRMED bit-precisely")
