import struct,os
from fractions import Fraction
d="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffedge"
def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def revbits(c,l):
    r=0
    for i in range(l):
        r=(r<<1)|((c>>i)&1)
    return r
def build_table(lengths):
    # lengths: list int, len n
    n=len(lengths)
    maxlen=max(lengths) if lengths else 0
    if maxlen==0:
        return None,0,"empty"
    if maxlen>10:
        return None,maxlen,f"maxlen {maxlen}>10"
    # Kraft scaled to 10
    s=sum(1<<(10-l) for l in lengths if l)
    if s!=1024:
        return None,maxlen,f"kraft {s}!=1024"
    from collections import Counter
    cnt=[0]*11
    for l in lengths:
        if l<=10: cnt[l]+=1
    code=0; first=[0]*11
    for ln in range(1,11):
        code=(code+cnt[ln-1])<<1
        first[ln]=code
    nxt=list(first)
    size=1<<maxlen
    table=[None]*size
    for sym,l in enumerate(lengths):
        if l==0: continue
        c=nxt[l]; nxt[l]+=1
        idx=revbits(c,l)
        step=1<<l
        while idx<size:
            table[idx]=(sym<<8)|l
            idx+=step
    # check all filled
    if any(x is None for x in table):
        return None,maxlen,"table holes (incomplete despite kraft?)"
    return table,maxlen,"ok"
class Lane:
    def __init__(self,buf,base,ln):
        self.buf=buf; self.base=base; self.ln=ln; self.bitpos=0
    def avail_bits(self):
        return self.ln*8-self.bitpos
    def peek(self,n):
        # load up to 8 bytes from base+bitpos//8 within buf (allow beyond ln into following bytes for peek, but track)
        bytepos=self.base+(self.bitpos//8)
        bitoff=self.bitpos%8
        v=0
        for i in range(8):
            p=bytepos+i
            by=self.buf[p] if 0<=p<len(self.buf) else 0
            v|=by<<(8*i)
        v>>=bitoff
        if n>=64: return v
        return v&((1<<n)-1) if n>0 else 0
    def read(self,n):
        v=self.peek(n)
        self.bitpos+=n
        return v
    def abs_bitpos(self):
        return self.base*8+self.bitpos
def parse_block(path,blkidx=0):
    b=open(path,"rb").read()
    # walk to blkidx comp block
    pos=0; bi=0
    while True:
        tag=b[pos]
        if tag==0xFF: raise Exception("no such block")
        if tag==0x00:
            ds=u32(b,pos+1); pos+=5+ds; continue
        elif tag==0x01:
            if bi==blkidx: break
            fo=u16(b,pos+7); pos+=fo+10; bi+=1; continue
        else: raise Exception("badtag")
    ds=u32(b,pos+1); bo=u16(b,pos+5); fo=u16(b,pos+7)
    fp=pos+fo
    flags=u16(b,fp); tc=u16(b,fp+2); lc=u16(b,fp+4); litc=u16(b,fp+6); dc=u16(b,fp+8)
    modes=[flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
    counts=[litc,tc,lc,dc]
    names=["literals","tokens","lengths","distances"]
    print(f"block pos={pos} dec={ds} bo={bo} fo={fo} flags=0x{flags:04x} modes={modes} counts={counts}")
    rs=fo-bo
    last=b[pos+fo-1]
    ib=last>>3
    isize=max(4,(7*ib+12)//8)
    ps=rs-isize
    print(f" region={rs} ib={ib} isize={isize} payload={ps}")
    fields=[]
    for i in range(7):
        bitpos=i*ib
        bytepos=ps+(bitpos//8)
        lo=pos+bo+bytepos
        w=b[lo]|(b[lo+1]<<8)|(b[lo+2]<<16)|(b[lo+3]<<24)
        v=(w>>((bitpos%8)))&((1<<ib)-1)
        fields.append(v)
    starts=[]; s=0
    for v in fields:
        starts.append(s); s+=v
    starts.append(s)  # lane7 start
    lane_lens=fields+[ps-s]
    print(f" fields={fields} lane_lens={lane_lens} starts={starts}")
    # region bytes for lanes: payload bytes only? Lanes read from region start, but isolated to their slice for valid decode.
    # Build buf = whole file for peek beyond (allow loads beyond payload)
    # Lane base = pos+bo+start[i], ln=lane_lens[i]
    lanes=[Lane(b,pos+bo+starts[i],lane_lens[i]) for i in range(8)]
    # decode order: literals(0), tokens(1), lengths(2), distances(3)
    order=[0,1,2,3]
    for oi in order:
        m=modes[oi]; c=counts[oi]; nm=names[oi]
        print(f"--- substream {nm} mode={m} count={c} lane_bitpos={[l.bitpos for l in lanes]}")
        if m!=2:
            print(f"    skip (not HUFFMAN)")
            continue
        # header from lane0 only
        # meta lengths 11x3
        if lanes[0].avail_bits()<33:
            print(f"    !! lane0 avail {lanes[0].avail_bits()} <33 for meta")
            return
        meta=[lanes[0].read(3) for _ in range(11)]
        print(f"    meta_lengths={meta}")
        # check meta lengths >7? 3-bit max 7, so never >7 by construction. But record.
        # build meta table
        mtable,mmax,mmsg=build_table(meta)
        print(f"    meta table: maxlen={mmax} msg={mmsg}")
        if mtable is None:
            print(f"    !! META KRAFT FAIL, stop")
            # still try to read bitmap? need bitpos for next? but stop here
            return
        # group bitmap 32 bits
        if lanes[0].avail_bits()<32:
            print(f"    !! lane0 avail {lanes[0].avail_bits()} <32 for bitmap")
            return
        gb=lanes[0].read(32)
        print(f"    group_bitmap=0x{gb:08x} pop={bin(gb).count('1')} used={8*bin(gb).count('1')}")
        if gb==0:
            print(f"    !! group_bitmap zero")
            return
        used=8*bin(gb).count('1')
        # decode used symbols round-robin across 8 lanes, batched 40 (refills irrelevant for bitpos model)
        # need to track lane assignment i%8
        lens_vals=[]
        ok=True
        for i in range(used):
            li=i%8
            L=lanes[li]
            # peek mmax, index
            if L.avail_bits()<mmax:
                print(f"    !! lane{li} exhausted at used i={i} avail={L.avail_bits()} need peek {mmax}")
                ok=False; break
            idx=L.peek(mmax)
            ent=mtable[idx]
            if ent is None:
                print(f"    !! meta hole at i={i} lane{li} idx=0x{idx:x}")
                ok=False; break
            sym=ent>>8; ln=ent&0xFF
            # check avail for actual len (should be <=mmax, so ok)
            L.bitpos+=ln
            lens_vals.append(sym)
            # batch refill every 40? no-op for bitpos
        if not ok:
            print(f"    used decode failed after {len(lens_vals)}/{used}")
            return
        print(f"    decoded {len(lens_vals)} lengths: min={min(lens_vals)} max={max(lens_vals)} distinct={sorted(set(lens_vals))}")
        # check lengths 0..10?
        if max(lens_vals)>10:
            print(f"    !! length >10 present: {max(lens_vals)}")
        # scatter
        full=[0]*256
        p=0
        for g in range(32):
            if (gb>>g)&1:
                for k in range(8):
                    full[8*g+k]=lens_vals[p]; p+=1
        # build main
        mt2,mm2,msg2=build_table(full)
        nz=sum(1 for x in full if x)
        print(f"    main table: nonzero={nz} maxlen={mm2} msg={msg2}")
        if mt2 is None:
            print(f"    !! MAIN KRAFT FAIL")
            # compute kraft sum for diagnostics
            s=sum(1<<(10-l) for l in full if l)
            print(f"    kraft sum={s} (want 1024) over={s>1024} under={s<1024}")
            return
        # decode count symbols round-robin
        # for distances, count=dc symbols, then suffix pass later (skip suffix for header walk)
        for i in range(c):
            li=i%8
            L=lanes[li]
            if L.avail_bits()<mm2:
                print(f"    !! lane{li} exhausted at sym i={i}/{c} avail={L.avail_bits()} need {mm2}")
                ok=False; break
            idx=L.peek(mm2)
            ent=mt2[idx]
            if ent is None:
                print(f"    !! main hole at i={i}")
                ok=False; break
            ln=ent&0xFF
            L.bitpos+=ln
        if not ok:
            print(f"    sym decode failed")
            return
        print(f"    decoded {c} symbols ok, lane_bitpos={[l.bitpos for l in lanes]} lane_avail={[l.avail_bits() for l in lanes]}")
    print("header walk done")
if __name__=="__main__":
    import sys
    parse_block(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 0)
