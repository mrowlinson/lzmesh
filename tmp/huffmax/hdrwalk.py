#!/usr/bin/env python3
"""hdrwalk.py — own Huffman header walk per allowed Part A S3.5/S3.7/S3.8.
Usage: hdrwalk.py <encfile> [blockidx]
Parses lane payloads, walks substream headers, reports meta/length tables + Kraft.
No LZMESH-repo reads. Terse output.
"""
import struct, sys
from fractions import Fraction

def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def revbits(c,l):
    r=0
    for i in range(l):
        r=(r<<1)|((c>>i)&1)
    return r

class Lane:
    def __init__(self, data):
        self.d=data; self.pos=0  # bitpos
    def avail(self): return len(self.d)*8 - self.pos
    def peek(self,n):
        # LSB-first: bit k of stream = bit (pos+k)%8 of byte (pos+k)//8
        v=0
        for i in range(n):
            p=self.pos+i
            bi=p//8; bo=p%8
            if bi>=len(self.d):
                # overrun: return None marker via exception
                raise IndexError(f"lane overrun pos={self.pos} n={n} lenbytes={len(self.d)}")
            v|=( (self.d[bi]>>bo)&1 )<<i
        return v
    def get(self,n):
        v=self.peek(n); self.pos+=n; return v

def kraft_sum(lengths):
    # exact Fraction sum 2^-len over nonzero
    s=Fraction(0)
    for L in lengths:
        if L: s+=Fraction(1,1<<L)
    return s

def kraft1024(lengths):
    return sum((1<<(10-L)) for L in lengths if L)

def build_table(lengths):
    """canonical codes ascending symbol order. Returns (table dict revcode->(sym,len), maxlen, first_code)"""
    maxlen=max(lengths) if any(lengths) else 0
    count=[0]*(maxlen+1)
    for L in lengths:
        if L: count[L]+=1
    code=0
    first={}
    for ln in range(1,maxlen+1):
        code=(code+count[ln-1])<<1
        first[ln]=code
    # assign
    nxt=dict(first)
    tab={}  # (revcode,len)->sym ; for decode we need fast lookup by (bits,len)
    for sym,L in enumerate(lengths):
        if L:
            c=nxt[L]; nxt[L]+=1
            tab[(revbits(c,L),L)]=sym
    return tab,maxlen,first,count

def decode_one(lane, tab, maxlen):
    # LSB-first: peek maxlen bits = reversed code + extra; try increasing len
    bits=lane.peek(maxlen)
    for L in range(1,maxlen+1):
        key=(bits&((1<<L)-1),L)
        if key in tab:
            lane.get(L)
            return tab[key]
    raise ValueError(f"no code for bits=0x{bits:x} maxlen={maxlen} pos={lane.pos}")

def parse_block(path, want=0):
    b=open(path,'rb').read()
    pos=0; bi=0
    while True:
        tag=b[pos]
        if tag==0xFF: print("END"); return
        if tag==0x00:
            ds=u32(b,pos+1); pos+=5+ds; bi+=1; continue
        if tag!=0x01: print("BADTAG"); return
        if bi==want: break
        fo=u16(b,pos+7); pos+=fo+10; bi+=1
    ds=u32(b,pos+1); bo=u16(b,pos+5); fo=u16(b,pos+7)
    flags=u16(b,pos+fo); tc=u16(b,pos+fo+2); lc=u16(b,pos+fo+4)
    litc=u16(b,pos+fo+6); dc=u16(b,pos+fo+8)
    modes=[(flags>>(3*i))&7 for i in range(4)]
    counts=[litc,tc,lc,dc]
    names=['literals','tokens','lengths','distances']
    print(f"blk{want} pos={pos} ds={ds} bo={bo} fo={fo} flags=0x{flags:04x} modes={modes} counts={counts}")
    rs=fo-bo
    last=b[pos+fo-1]; ib=last>>3
    isize=max(4,(7*ib+12)//8); ps=rs-isize
    print(f"region={rs} ib={ib} isize={isize} ps={ps}")
    base=pos+bo
    # lane lens
    lens=[]
    for i in range(7):
        bit=i*ib; byte=ps+bit//8
        buf=b[base+byte:base+byte+4]
        if len(buf)<4: buf+=b'\x00'*(4-len(buf))
        w=struct.unpack_from('<I',buf,0)[0]
        lens.append((w>>(bit%8))&((1<<ib)-1))
    lane7=ps-sum(lens)
    lens.append(lane7)
    print(f"lens={lens} sum={sum(lens)} ps={ps}")
    payload=b[base:base+ps]
    lanes=[]
    off=0
    for i,L in enumerate(lens):
        lanes.append(Lane(payload[off:off+L]))
        off+=L
    print(f"lane_bytes={[len(l.d) for l in lanes]}")
    # walk HUFFMAN substreams in order 0..3
    for si in range(4):
        if modes[si]!=2:
            print(f"-- sub{si} {names[si]} mode={modes[si]} count={counts[si]} SKIP (not HUFF)")
            continue
        cnt=counts[si]
        print(f"-- sub{si} {names[si]} HUFF count={cnt}")
        print(f"   lane_bitpos_before={[l.pos for l in lanes]}")
        try:
            meta=[lanes[0].get(3) for _ in range(11)]
        except IndexError as e:
            print(f"   META READ FAIL {e}"); return
        print(f"   meta_lengths={meta} maxmeta={max(meta)}")
        ks=kraft_sum(meta); k1=kraft1024(meta)
        print(f"   meta Kraft exact={ks} ==1? {ks==1} kraft1024={k1}")
        try:
            gbits=lanes[0].get(32)
        except IndexError as e:
            print(f"   BITMAP READ FAIL {e}"); return
        print(f"   group_bitmap=0x{gbits:08x} pop={bin(gbits).count('1')}")
        if gbits==0:
            print("   bitmap zero -> reject per S3.8.a"); return
        mtab,mmax,mfirst,mcount=build_table(meta)
        print(f"   meta maxlen={mmax} counts={mcount} first={mfirst}")
        used=8*bin(gbits).count('1')
        print(f"   used={used}")
        # decode used lengths round-robin
        lens_dec=[]
        try:
            for i in range(used):
                s=decode_one(lanes[i%8],mtab,mmax)
                lens_dec.append(s)
        except (IndexError,ValueError) as e:
            print(f"   LENGTH-DECODE FAIL at i={len(lens_dec)}/{used}: {e}")
            print(f"   lane_bitpos={[l.pos for l in lanes]} lane_avail={[l.avail() for l in lanes]}")
            return
        print(f"   decoded_lengths n={len(lens_dec)} min={min(lens_dec)} max={max(lens_dec)} distinct={sorted(set(lens_dec))}")
        # scatter
        full=[0]*256
        it=iter(lens_dec)
        for g in range(32):
            if (gbits>>g)&1:
                for k in range(8):
                    full[8*g+k]=next(it)
        nz=sum(1 for x in full if x)
        print(f"   scattered nonzero={nz}/256 maxlen={max(full)}")
        ks2=kraft_sum(full); k2=kraft1024(full)
        print(f"   main Kraft exact={ks2} ==1? {ks2==1} kraft1024={k2}")
        # show histogram of lengths
        from collections import Counter
        print(f"   len_hist={sorted(Counter(full).items())}")
        # build main table, decode count symbols round-robin (but don't store all if huge)
        maintab,mainmax,_,_=build_table(full)
        print(f"   main maxlen={mainmax}")
        try:
            for i in range(cnt):
                s=decode_one(lanes[i%8],maintab,mainmax)
        except (IndexError,ValueError) as e:
            print(f"   SYMBOL-DECODE FAIL at i? : {e}")
            print(f"   lane_bitpos={[l.pos for l in lanes]}")
            return
        print(f"   symbols decoded OK cnt={cnt}")
        print(f"   lane_bitpos_after={[l.pos for l in lanes]}")
    # distance suffix pass if distances HUFF and dc>0? need suffix_bits per symbol — skip full suffix walk
    print("header walk done")

if __name__=='__main__':
    parse_block(sys.argv[1], int(sys.argv[2]) if len(sys.argv)>2 else 0)
