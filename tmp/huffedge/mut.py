import struct,os,subprocess,copy
from fractions import Fraction
d="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/huffedge"
PROBE=os.path.join(d,"probe")
def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def revbits(c,l):
    r=0
    for i in range(l):
        r=(r<<1)|((c>>i)&1)
    return r
def build_table(lengths):
    n=len(lengths)
    maxlen=max(lengths) if lengths else 0
    if maxlen==0: return None,0,"empty"
    if maxlen>10: return None,maxlen,f"maxlen {maxlen}>10"
    s=sum(1<<(10-l) for l in lengths if l)
    if s!=1024: return None,maxlen,f"kraft {s}!=1024"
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
    if any(x is None for x in table):
        return None,maxlen,"holes"
    return table,maxlen,"ok"
def kraft_sum(lengths):
    return sum(1<<(10-l) for l in lengths if l)
class Lane:
    def __init__(self,buf,base,ln):
        self.buf=buf; self.base=base; self.ln=ln; self.bitpos=0
    def avail(self): return self.ln*8-self.bitpos
    def peek(self,n):
        bytepos=self.base+(self.bitpos//8); bitoff=self.bitpos%8
        v=0
        for i in range(8):
            p=bytepos+i
            by=self.buf[p] if 0<=p<len(self.buf) else 0
            v|=by<<(8*i)
        v>>=bitoff
        return v&((1<<n)-1) if n<64 else v
    def read(self,n):
        v=self.peek(n); self.bitpos+=n; return v
def parse_file(path):
    b=bytearray(open(path,"rb").read())
    # assume single block at pos0 for mutation targets; but handle multi by returning list
    blocks=[]; pos=0
    while True:
        tag=b[pos]
        if tag==0xFF: break
        if tag==0x00:
            ds=u32(b,pos+1); blocks.append({"pos":pos,"tag":0,"dec":ds}); pos+=5+ds
        elif tag==0x01:
            ds=u32(b,pos+1); bo=u16(b,pos+5); fo=u16(b,pos+7)
            fp=pos+fo; flags=u16(b,fp); tc=u16(b,fp+2); lc=u16(b,fp+4); litc=u16(b,fp+6); dc=u16(b,fp+8)
            modes=[flags&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]; counts=[litc,tc,lc,dc]
            rs=fo-bo; last=b[pos+fo-1]; ib=last>>3; isize=max(4,(7*ib+12)//8); ps=rs-isize
            fields=[]
            for i in range(7):
                bitpos=i*ib; bytepos=ps+(bitpos//8); lo=pos+bo+bytepos
                w=b[lo]|(b[lo+1]<<8)|(b[lo+2]<<16)|(b[lo+3]<<24)
                v=(w>>((bitpos%8)))&((1<<ib)-1)
                fields.append(v)
            starts=[]; s=0
            for v in fields: starts.append(s); s+=v
            starts.append(s); lane_lens=fields+[ps-s]
            blocks.append({"pos":pos,"tag":1,"dec":ds,"bo":bo,"fo":fo,"flags":flags,"modes":modes,"counts":counts,"ib":ib,"isize":isize,"ps":ps,"fields":fields,"starts":starts,"lane_lens":lane_lens})
            pos+=fo+10
        else: raise Exception("badtag")
    return b,blocks
def walk_headers(b,blk):
    # returns records for HUFFMAN substreams in decode order, with bit positions
    names=["literals","tokens","lengths","distances"]
    pos=blk["pos"]; bo=blk["bo"]
    lanes=[Lane(b,pos+bo+blk["starts"][i],blk["lane_lens"][i]) for i in range(8)]
    recs=[]
    for oi in [0,1,2,3]:
        m=blk["modes"][oi]; c=blk["counts"][oi]
        if m!=2: continue
        r={"sub":names[oi],"oi":oi,"count":c,"lane0_start":lanes[0].bitpos}
        meta=[lanes[0].read(3) for _ in range(11)]
        r["meta"]=list(meta)
        mtable,mmax,mmsg=build_table(meta)
        r["meta_max"]=mmax; r["meta_msg"]=mmsg
        if mtable is None:
            r["fail"]="meta"; recs.append(r); return recs,lanes
        gb=lanes[0].read(32)
        r["bitmap"]=gb; r["lane0_after_hdr"]=lanes[0].bitpos
        used=8*bin(gb).count("1")
        r["used"]=used
        if gb==0:
            r["fail"]="bitmap0"; recs.append(r); return recs,lanes
        # decode used
        symrecs=[]; lens=[]
        for i in range(used):
            li=i%8; L=lanes[li]
            start=L.bitpos
            idx=L.peek(mmax); ent=mtable[idx]
            if ent is None:
                r["fail"]=f"meta hole @{i}"; recs.append(r); return recs,lanes
            sym=ent>>8; ln=ent&0xFF
            L.bitpos+=ln
            symrecs.append({"i":i,"lane":li,"start":start,"len":ln,"val":sym})
            lens.append(sym)
        r["lenrecs"]=symrecs; r["lens_vals"]=lens
        full=[0]*256; p=0
        for g in range(32):
            if (gb>>g)&1:
                for k in range(8):
                    full[8*g+k]=lens[p]; p+=1
        r["full"]=full
        mt2,mm2,msg2=build_table(full)
        r["main_max"]=mm2; r["main_msg"]=msg2; r["main_nz"]=sum(1 for x in full if x)
        if mt2 is None:
            r["fail"]="main"; r["kraft"]=kraft_sum(full); recs.append(r); return recs,lanes
        # decode count symbols (record bitpos but don't store all values for large counts? store first few + bitpos)
        for i in range(c):
            li=i%8; L=lanes[li]
            idx=L.peek(mm2); ent=mt2[idx]
            if ent is None:
                r["fail"]=f"main hole @{i}"; break
            L.bitpos+=ent&0xFF
        r["lane_bp_after"]=[l.bitpos for l in lanes]
        recs.append(r)
    return recs,lanes
def bit_flip(buf,abs_byte,bit):
    buf[abs_byte]^=(1<<bit)
def lane_bit_to_file(lane_base,lane_bitpos):
    # lane_bitpos counts from lane start; file byte = lane_base + bitpos//8, bit = bitpos%8 (LSB-first)
    return lane_base+(lane_bitpos//8), (lane_bitpos%8)
def test_decode(mut_bytes,tag):
    mp=os.path.join(d,f"mut_{tag}.lzmesh")
    outp=os.path.join(d,f"mut_{tag}.out")
    open(mp,"wb").write(mut_bytes)
    # decode via probe
    p=subprocess.run([PROBE,"dec",mp,outp],capture_output=True,text=True)
    # stdout last line is size
    try:
        sz=int(p.stdout.strip().split()[-1])
    except: sz=-1
    return sz,p.stderr.strip()
if __name__=="__main__":
    import sys
    b,blks=parse_file(sys.argv[1])
    print(f"blocks={len(blks)}")
    for bi,blk in enumerate(blks):
        print(f"blk{bi} {blk}")
        if blk["tag"]==1:
            recs,lanes=walk_headers(b,blk)
            for r in recs:
                print(f"  {r['sub']} meta={r.get('meta')} max={r.get('meta_max')} {r.get('meta_msg')} bitmap=0x{r.get('bitmap',0):08x} used={r.get('used')} main_nz={r.get('main_nz')} main_max={r.get('main_max')} {r.get('main_msg')} fail={r.get('fail')}")
