#!/usr/bin/env python3
import struct,sys,os
def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def revbits(c,l):
    r=0
    for i in range(l): r=(r<<1)|((c>>i)&1)
    return r
class Lane:
    def __init__(self,bs): self.b=bs; self.p=0
    def nbits(self): return len(self.b)*8
    def read(self,n):
        if n==0: return 0
        if self.p+n>len(self.b)*8: raise ValueError(f"lane-overread need={n} pos={self.p} lenbits={len(self.b)*8}")
        v=0
        for i in range(n):
            bi=self.p+i; by=bi//8; bo=bi%8
            bit=(self.b[by]>>bo)&1
            v|=(bit<<i)
        self.p+=n
        return v
    def peek(self,n):
        if n==0: return 0
        if self.p+n>len(self.b)*8: raise ValueError("peek-overread")
        v=0
        for i in range(n):
            bi=self.p+i; by=bi//8; bo=bi%8
            bit=(self.b[by]>>bo)&1
            v|=(bit<<i)
        return v
def build_huff(lengths):
    # lengths list len N, values 0..10. returns (table, maxlen) table size 1<<maxlen entries (sym<<8)|len, or None if invalid
    maxlen=max(lengths) if lengths else 0
    if maxlen==0: return None,0
    if maxlen>10: raise ValueError(f"maxlen {maxlen}>10")
    # Kraft check base 10: sum 2^(10-len)==1024
    s=sum(1<<(10-l) for l in lengths if l)
    if s!=1024: raise ValueError(f"Kraft {s}!=1024 maxlen={maxlen} nonzero={sum(1 for l in lengths if l)}")
    cnt=[0]*11
    for l in lengths:
        if l: cnt[l]+=1
    code=0; first=[0]*11
    for ln in range(1,maxlen+1):
        code=(code+cnt[ln-1])<<1
        first[ln]=code
    nxt=list(first)
    n=1<<maxlen
    tab=[None]*n
    for sym,l in enumerate(lengths):
        if not l: continue
        c=nxt[l]; nxt[l]+=1
        idx=revbits(c,l)
        step=1<<l
        e=(sym<<8)|l
        j=idx
        while j<n:
            tab[j]=e
            j+=step
    if any(x is None for x in tab): raise ValueError("table-incomplete")
    return tab,maxlen
def huff_decode_one(lane,tab,maxlen):
    v=lane.peek(maxlen)
    e=tab[v]
    ln=e&0xFF; sym=e>>8
    # consume ln bits (need to re-read? peek already, now advance)
    lane.read(ln)
    return sym
def parse_enc(path):
    b=open(path,'rb').read()
    n=len(b)
    pos=0; blocks=[]
    while True:
        if pos>=n: return {"err":"trunc-no-end","blocks":blocks}
        tag=b[pos]
        if tag==0xFF:
            pos+=1
            break
        elif tag==0x00:
            if pos+5>n: return {"err":"trunc-raw-hdr","blocks":blocks}
            ds=u32(b,pos+1)
            blocks.append({"type":"raw","off":pos,"ds":ds,"tot":5+ds})
            pos+=5+ds
        elif tag==0x01:
            if pos+9>n: return {"err":"trunc-comp-hdr","blocks":blocks}
            ds=u32(b,pos+1); bo=u16(b,pos+5); fo=u16(b,pos+7)
            blocks.append({"type":"comp","off":pos,"ds":ds,"bo":bo,"fo":fo,"tot":fo+10})
            pos+=fo+10
        else:
            return {"err":f"badtag {tag:#x} at {pos}","blocks":blocks}
    return {"blocks":blocks,"total":pos,"size":n,"trail":n-pos,"bytes":b}
def parse_comp(b,blk):
    off=blk["off"]; ds=blk["ds"]; bo=blk["bo"]; fo=blk["fo"]
    # footer at off+fo
    fbase=off+fo
    flags=u16(b,fbase); tc=u16(b,fbase+2); lc=u16(b,fbase+4); litc=u16(b,fbase+6); dc=u16(b,fbase+8)
    ml=flags&7; mt=(flags>>3)&7; mlen=(flags>>6)&7; md=(flags>>9)&7
    res={"off":off,"ds":ds,"bo":bo,"fo":fo,"flags":flags,"tc":tc,"lc":lc,"litc":litc,"dc":dc,"ml":ml,"mt":mt,"mlen":mlen,"md":md}
    # byte region
    br_start=off+9; br_end=off+bo
    if br_end<br_start: res["err"]="bo<9"; return res
    br=b[br_start:br_end]
    res["br_len"]=len(br)
    res["br_hex"]=br.hex()
    cur=0
    def take_raw(cnt):
        nonlocal cur
        if cur+cnt>len(br): raise ValueError(f"byteregion-overrun raw cnt={cnt} cur={cur} len={len(br)}")
        v=list(br[cur:cur+cnt]); cur+=cnt; return v
    def take_rep(cnt):
        nonlocal cur
        if cnt==0: return []
        if cur+1>len(br): raise ValueError("byteregion-overrun rep")
        v=br[cur]; cur+=1; return [v]*cnt
    lits=toks=lens=dsyms=None
    # lits
    if litc==0: lits=[]
    elif ml==0: lits=take_raw(litc)
    elif ml==1: lits=take_rep(litc)
    elif ml==2: lits="HUFFMAN"
    else: res["err"]=f"bad-mode-ml {ml}"; return res
    if tc==0: toks=[]
    elif mt==0: toks=take_raw(tc)
    elif mt==1: toks=take_rep(tc)
    elif mt==2: toks="HUFFMAN"
    else: res["err"]=f"bad-mode-mt {mt}"; return res
    if lc==0: lens=[]
    elif mlen==0: lens=take_raw(lc)
    elif mlen==1: lens=take_rep(lc)
    elif mlen==2: lens="HUFFMAN"
    else: res["err"]=f"bad-mode-mlen {mlen}"; return res
    if dc==0: dsyms=[]
    elif md==0: dsyms=take_raw(dc)
    elif md==1: dsyms=take_rep(dc)
    elif md==2: dsyms="HUFFMAN"
    else: res["err"]=f"bad-mode-md {md}"; return res
    res["cur"]=cur; res["lits"]=lits; res["toks"]=toks; res["lens"]=lens; res["dsyms_raw"]=dsyms
    # bitstream region
    bs_start=off+bo; bs_end=off+fo
    region=b[bs_start:bs_end]
    res["region_len"]=len(region); res["region_hex"]=region.hex()
    # lanes
    lanes=None; bitpos=None; ib=None; idx_sz=None; pay_sz=None; lane_lens=None
    if len(region)>0:
        ib=region[-1]>>3
        idx_sz=max(4,(7*ib+12)//8)
        pay_sz=len(region)-idx_sz
        res["ib"]=ib; res["idx_sz"]=idx_sz; res["pay_sz"]=pay_sz
        if not (1<=ib<=23): res["err"]=f"ib {ib} out of range"; return res
        if len(region)<=idx_sz: res["err"]="region<=idx"; return res
        # extract lane lens 0..6
        idx_bytes=region[pay_sz:]
        # bit array LSB-first
        def getbits(bit_off,n):
            v=0
            for i in range(n):
                bi=bit_off+i; by=bi//8; boff=bi%8
                if by>=len(idx_bytes): raise ValueError("idx-overread")
                bit=(idx_bytes[by]>>boff)&1
                v|=(bit<<i)
            return v
        lane_lens=[]
        for i in range(7):
            v=getbits(i*ib,ib)
            lane_lens.append(v)
        s=sum(lane_lens)
        if s>pay_sz: res["err"]=f"lane-sum {s}>pay {pay_sz}"; return res
        l7=pay_sz-s
        lane_lens.append(l7)
        res["lane_lens"]=lane_lens
        # slice payload
        pay=region[:pay_sz]
        offs=0
        lane_bytes=[]
        for i in range(8):
            ln=lane_lens[i]
            lane_bytes.append(pay[offs:offs+ln])
            offs+=ln
        lanes=[Lane(x) for x in lane_bytes]
        res["lanes"]=lanes
    else:
        res["ib"]=None; res["lane_lens"]=None; res["lanes"]=None
    # Huffman decode if needed
    def need_huff(): return lits=="HUFFMAN" or toks=="HUFFMAN" or lens=="HUFFMAN" or dsyms=="HUFFMAN"
    if need_huff():
        if lanes is None:
            res["err"]="huffman-needs-bitstream-empty"; return res
        try:
            # decode in order
            for name,cnt in (("lits",litc),("toks",tc),("lens",lc),("dsyms",dc)):
                curval=res["lits"] if name=="lits" else res["toks"] if name=="toks" else res["lens"] if name=="lens" else res["dsyms_raw"]
                if curval!="HUFFMAN": continue
                # header from lane0
                meta=[lanes[0].read(3) for _ in range(11)]
                gb=lanes[0].read(32)
                if gb==0:
                    res["err"]=f"{name}-groupbitmap-zero"; return res
                mtab,mmax=build_huff(meta)
                used=8*bin(gb).count("1")
                # decode used lengths round-robin
                plen=[]
                for j in range(used):
                    s=huff_decode_one(lanes[j%8],mtab,mmax)
                    plen.append(s)
                # scatter
                lengths=[0]*256
                pi=0
                for g in range(32):
                    if (gb>>g)&1:
                        for k in range(8):
                            lengths[8*g+k]=plen[pi]; pi+=1
                tab,mx=build_huff(lengths)
                out=[]
                for k in range(cnt):
                    s=huff_decode_one(lanes[k%8],tab,mx)
                    out.append(s)
                if name=="lits": res["lits"]=out; lits=out
                elif name=="toks": res["toks"]=out; toks=out
                elif name=="lens": res["lens"]=out; lens=out
                else: res["dsyms_raw"]=out; dsyms=out
                res[f"{name}_meta"]=meta; res[f"{name}_gb"]=f"{gb:08x}"
        except Exception as ex:
            res["err"]=f"huff-fail {ex}"; return res
    # suffixes
    dsyms=res["dsyms_raw"]
    if isinstance(dsyms,str):
        res["err"]="dsyms-still-huffman"; return res
    sufs=[]; dists=[]
    if dc>0:
        # need lanes if any sb>0
        need_sb=max([(d>>3) for d in dsyms],default=0)
        if need_sb>0:
            if lanes is None:
                res["err"]="suffix-needs-lanes-empty"; return res
            try:
                for j,dv in enumerate(dsyms):
                    sb=dv>>3
                    s=lanes[j%8].read(sb) if sb else 0
                    sufs.append(s)
                    dist=(8<<sb)+(dv&7)+8*s-7
                    dists.append(dist)
            except Exception as ex:
                res["err"]=f"suffix-fail {ex}"; return res
        else:
            for dv in dsyms:
                sufs.append(0)
                dist=(8<<0)+(dv&7)-7
                dists.append(dist)
    res["sufs"]=sufs; res["dists"]=dists
    # lane bitpos
    if lanes is not None:
        res["lane_pos"]=[l.p for l in lanes]
    return res
def tok_info(t):
    lit=t>>6&3; nd=(t>>5)&1
    if nd: ls=t&31; lim=31
    else: rep=(t>>3)&3; ls=t&7; lim=7
    if nd: return {"t":t,"lit":lit,"nd":1,"ls":ls,"lim":lim,"m":ls+2 if ls!=lim else "esc"}
    else: return {"t":t,"lit":lit,"nd":0,"rep":rep,"ls":ls,"lim":lim,"m":ls+2 if ls!=lim else "esc"}
if __name__=="__main__":
    import json
    p=parse_enc(sys.argv[1])
    print(f"blocks={len(p['blocks'])} total={p.get('total')} size={p.get('size')} trail={p.get('trail')} err={p.get('err')}")
    for i,blk in enumerate(p["blocks"]):
        print(f"blk{i} {blk}")
        if blk["type"]=="comp":
            r=parse_comp(p["bytes"],blk)
            # trim lanes objects for print
            rp=dict(r); rp.pop("lanes",None)
            print(f"  comp {rp}")
            if isinstance(r.get("toks"),list):
                print(f"  toks_info {[tok_info(t) for t in r['toks']]}")
