# parse.py — own LZMESH block/lane/Huffman parser. verifies pads, reports modes/counts/tables.
import struct, math
def rev(v,n):
    r=0
    for i in range(n): r|=((v>>i)&1)<<(n-1-i)
    return r
def build_table(lengths):
    # lengths: list indexed by sym. returns (table list of (sym,len), maxlen)
    maxl=max(lengths) if any(lengths) else 0
    if maxl==0: return [],0
    cnt=[0]*(maxl+1)
    for L in lengths:
        if L: cnt[L]+=1
    code=0; first={}
    for l in range(1,maxl+1):
        code=(code+cnt[l-1])<<1; first[l]=code
    nxt=dict(first); codes={}
    for s,L in enumerate(lengths):
        if L: codes[s]=(nxt[L],L); nxt[L]+=1
    t=[None]*(1<<maxl)
    for s,(c,L) in codes.items():
        idx=rev(c,L); st=1<<L
        while idx<(1<<maxl):
            t[idx]=(s,L); idx+=st
    return t,maxl
class Lanes:
    def __init__(self,laneb):
        self.b=laneb; self.pos=[0]*8
    def read(self,lane,n):
        v=0
        for i in range(n):
            p=self.pos[lane]; by=p//8; bi=p%8
            if by>=len(self.b[lane]): raise IndexError(f"lane{lane} overrun at bit {p}")
            if (self.b[lane][by]>>bi)&1: v|=(1<<i)
            self.pos[lane]+=1
        return v
    def decode_one(self,lane,table,maxl):
        # peek maxl
        p=self.pos[lane]
        v=0
        for i in range(maxl):
            by=(p+i)//8; bi=(p+i)%8
            if by<len(self.b[lane]) and ((self.b[lane][by]>>bi)&1): v|=(1<<i)
        e=table[v]
        if e is None: raise ValueError(f"bad code lane{lane} idx {v}")
        s,L=e; self.pos[lane]+=L
        return s
def parse_stream(src):
    out=[]; pos=0
    while True:
        tag=src[pos]
        if tag==0xFF:
            out.append(("END",pos)); pos+=1; break
        elif tag==0x00:
            ds=struct.unpack_from("<I",src,pos+1)[0]
            out.append(("RAW",pos,ds)); pos+=5+ds
        elif tag==0x01:
            ds,boff,foff=struct.unpack_from("<IHH",src,pos+1)
            blk=src[pos:pos+foff+10]
            out.append(("COMP",pos,ds,boff,foff,parse_comp(blk)))
            pos+=foff+10
        else: raise ValueError(f"bad tag {tag:#x} at {pos}")
    return out,pos
def parse_comp(blk):
    ds,boff,foff=struct.unpack_from("<IHH",blk,1)
    flags,tc,lc,litc,dc=struct.unpack_from("<HHHHH",blk,foff)
    modes=[(flags>>(3*i))&7 for i in range(4)]
    counts=[litc,tc,lc,dc]
    region=blk[boff:foff]
    res={"ds":ds,"boff":boff,"foff":foff,"flags":flags,"modes":modes,"counts":counts,"region":len(region)}
    if len(region)==0:
        res["lanes"]=[b""]*8; res["ib"]=0; res["pads"]="empty-ok"
        return res
    ib=region[-1]>>3
    idxsz=max(4,(7*ib+12)//8)
    payload=region[:len(region)-idxsz]; idx=region[len(region)-idxsz:]
    acc=0
    for i,b in enumerate(idx): acc|=b<<(i*8)
    lens=[(acc>>(i*ib))&((1<<ib)-1) for i in range(7)]
    l7=len(payload)-sum(lens)
    lens.append(l7)
    laneb=[]; o=0
    for L in lens:
        laneb.append(payload[o:o+L]); o+=L
    res["ib"]=ib; res["idxsz"]=idxsz; res["lanelens"]=lens
    # decode HUFFMAN substreams in order lit,tok,len,dist
    ln=Lanes(laneb); info=[]
    order=[0,1,2,3]; syms_by={}; suf=[]
    try:
        for si in order:
            if modes[si]!=2: continue
            meta=[ln.read(0,3) for _ in range(11)]
            bmp=ln.read(0,32)
            groups=[g for g in range(32) if (bmp>>g)&1]
            mt,mtmax=build_table(meta)
            used=8*len(groups)
            packed=[ln.decode_one(j%8,mt,mtmax) for j in range(used)]
            main=[0]*256
            k=0
            for g in groups:
                for s in range(8*g,8*g+8):
                    if 8*g+s-8*g <256: main[8*g+(s-8*g)]=packed[k]; k+=1
            t,tmax=build_table(main)
            cnt=counts[si]
            syms=[ln.decode_one(i%8,t,tmax) for i in range(cnt)]
            syms_by[si]=syms
            info.append((si,{"meta":meta,"mtmax":mtmax,"bmp":f"{bmp:#010x}","groups":groups,"tmax":tmax,"nsyms":len(syms)}))
        # suffix pass
        if 3 in syms_by or (modes[3]!=2 and dc>0):
            # need dist syms: if HUFFMAN use decoded; if RAW from byte region
            if modes[3]==2: dsyms=syms_by[3]
            else:
                # byte region cursor: lit,tok,len,dist RAW/REPEAT payloads
                cur=9
                # lit
                if counts[0]>0:
                    if modes[0]==0: cur+=counts[0]
                    elif modes[0]==1: cur+=1
                if counts[1]>0:
                    if modes[1]==0: cur+=counts[1]
                    elif modes[1]==1: cur+=1
                if counts[2]>0:
                    if modes[2]==0: cur+=counts[2]
                    elif modes[2]==1: cur+=1
                if modes[3]==0: dsyms=list(blk[cur:cur+dc])
                elif modes[3]==1: dsyms=[blk[cur]]*dc
                else: dsyms=[]
            for i,sy in enumerate(dsyms):
                sb=sy>>3
                if sb>0: suf.append(ln.read(i%8,sb))
        res["huff"]=info; res["sufbits"]=len(suf)
        # pad check
        pads=[]
        for li in range(8):
            used=ln.pos[li]; total=len(laneb[li])*8; pad=total-used
            ok=True; pbits=0
            if pad>0:
                for i in range(used,total):
                    if (laneb[li][i//8]>>(i%8))&1: ok=False; pbits|=(1<<(i-used))
            pads.append((used,total,pad,ok))
        res["pads"]=pads; res["pad_ok"]=all(p[3] for p in pads)
    except Exception as e:
        res["parse_err"]=repr(e)
    return res
if __name__=="__main__":
    import sys,json
    src=open(sys.argv[1],"rb").read()
    blocks,end=parse_stream(src)
    print("end",end,"len",len(src))
    for b in blocks:
        if b[0]=="END": print("END at",b[1])
        elif b[0]=="RAW": print("RAW at",b[1],"ds",b[2])
        else:
            _,pos,ds,boff,foff,r=b
            print(f"COMP at {pos} ds={ds} boff={boff} foff={foff} modes={r['modes']} counts={r['counts']} ib={r.get('ib')} lanes={r.get('lanelens')} pads={r.get('pads')} pad_ok={r.get('pad_ok')} huff={r.get('huff')} err={r.get('parse_err')}")
