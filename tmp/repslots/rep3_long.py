#!/usr/bin/env python3
"""rep3_long.py — extend rep3 (Dt20) to L up to 32 + rep0 control L2..4"""
import subprocess, struct
H="./repslots_probe"
def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def parse_token(t):
    ls=(t>>6)&3; nd=(t>>5)&1
    if nd: return {"tok":t,"lit_short":ls,"new":1,"len_short":t&0x1F,"limit":31,"rep":None}
    else: return {"tok":t,"lit_short":ls,"new":0,"len_short":t&7,"limit":7,"rep":(t>>3)&3}
def parse_lanes(bs):
    n=len(bs)
    if n==0: return (b"",[0]*8,[0]*8,None)
    ib=bs[-1]>>3
    if not (1<=ib<=23): return None
    isize=max(4,(7*ib+12)//8)
    if n<=isize: return None
    psize=n-isize; payload=bs[:psize]; lens=[]
    for i in range(7):
        bit=i*ib; off=psize+(bit//8)
        buf=bs[off:]+b"\x00"*4 if off+4>len(bs) else bs[off:off+4]
        import struct as st; v=st.unpack_from('<I',buf,0)[0]
        lens.append((v>>(bit%8))&((1<<ib)-1))
    lens.append(psize-sum(lens))
    starts=[]; acc=0
    for i in range(8): starts.append(acc); acc+=lens[i]
    return (payload,lens,starts,ib)
def read_suf(payload,lens,starts,syms):
    bp=[0]*8; out=[]
    for i,s in enumerate(syms):
        sb=(s>>3)&0x1F; lo=s&7
        if sb==0: out.append((0,8+lo-7)); continue
        lane=i%8; L=lens[lane]; S=starts[lane]
        lb=payload[S:S+L] if L>0 else b""
        v=0
        for k in range(sb):
            ab=bp[lane]+k; bi=ab//8; ii=ab%8
            if bi>=len(lb): return None
            v|=(((lb[bi]>>ii)&1)<<k)
        bp[lane]+=sb
        out.append((v,(8<<sb)+lo+8*v-7))
    return out
def decode_block(path):
    b=open(path,'rb').read(); pos=0; blocks=[]
    while True:
        if pos>=len(b): break
        tag=b[pos]
        if tag==0xFF: break
        if tag==0x00:
            ds=u32(b,pos+1); blocks.append({"type":"raw","ds":ds}); pos+=5+ds
        elif tag==0x01:
            ds=u32(b,pos+1); bo=u16(b,pos+5); fo=u16(b,pos+7)
            fbase=pos+fo; flags=u16(b,fbase); tc=u16(b,fbase+2); lc=u16(b,fbase+4); litc=u16(b,fbase+6); dc=u16(b,fbase+8)
            ml=flags&7; mt=(flags>>3)&7; mlen=(flags>>6)&7; md=(flags>>9)&7
            bytereg=b[pos+9:pos+bo]; bs=b[pos+bo:pos+fo]
            cur=0; subs={}; ok=True
            for name,cnt,mode in [("lit",litc,ml),("tok",tc,mt),("len",lc,mlen),("dist",dc,md)]:
                if mode==0: subs[name]=bytereg[cur:cur+cnt]; cur+=cnt
                elif mode==1:
                    if cnt==0: subs[name]=b""
                    else: subs[name]=bytereg[cur:cur+1]*cnt; cur+=1
                else: ok=False; subs[name]=None
            dist_full=None
            if ok and subs["dist"] is not None:
                syms=list(subs["dist"])
                if any(((s>>3)&0x1F)>0 for s in syms):
                    li=parse_lanes(bs)
                    if li: r=read_suf(li[0],li[1],li[2],syms); dist_full=[d for _,d in r] if r else None
                else: dist_full=[8+(s&7)-7 for s in syms]
            blocks.append({"type":"comp","ds":ds,"modes":(ml,mt,mlen,md),"tc":tc,"lc":lc,"litc":litc,"dc":dc,"subs":subs,"dist_full":dist_full,"ok":ok})
            pos+=fo+10
        else: blocks.append({"type":"bad"}); break
    return blocks
def replay(bl):
    toks=bl["subs"]["tok"]; lensb=bl["subs"]["len"]; df=bl["dist_full"]
    if toks is None or lensb is None: return None
    ds=bl["ds"]; outpos=1; recent=[1,1,1,1]; lcur=0; dcur=0; infos=[]
    for i,t in enumerate(toks):
        p=parse_token(t)
        ls=p["lit_short"]
        if ls!=3: lr=ls
        else:
            e=lensb[lcur]; lcur+=1
            if e==255: e=u32(lensb,lcur); lcur+=4
            lr=3+e
        ms=p["len_short"]; lim=p["limit"]
        if ms!=lim: mc=ms
        else:
            e=lensb[lcur]; lcur+=1
            if e==255: e=u32(lensb,lcur); lcur+=4
            mc=lim+e
        mlen=mc+2
        if p["new"]:
            D=df[dcur] if (df and dcur<len(df)) else None; dcur+=1
        else: D=recent[p["rep"]]
        lit_start=outpos; lit_end=min(outpos+lr,ds)
        if lit_end>=ds: match_start=match_end=lit_end; outpos=lit_end
        else: match_start=outpos+lr; match_end=min(outpos+lr+mlen,ds); outpos=match_end
        infos.append({"i":i,"tok":t,"new":p["new"],"rep":p["rep"],"lit_run":lr,"match_len":mlen,"D":D,
            "lit_range":(lit_start,lit_end),"match_range":(match_start,match_end),"recent_before":list(recent)})
        if D is not None:
            sel=4 if p["new"] else p["rep"]
            d=D if p["new"] else recent[sel]
            for j in range(min(sel,3),0,-1): recent[j]=recent[j-1]
            recent[0]=d
        if outpos>=ds and i+1<len(toks): break
    return infos

hdr=bytes(range(0xF0,0x100))
A1=bytes(range(0x00,0x10)); gapA=bytes(range(0xE0,0xE4)); A2=A1
B1=bytes(range(0x10,0x20)); gapB=bytes(range(0xE4,0xEC)); B2=B1
C1=bytes(range(0x20,0x30)); gapC=bytes(range(0xD0,0xDC)); C2=C1
D1=bytes(range(0x30,0x40)); gapD=bytes(range(0xC0,0xD0)); D2=D1
prefix=hdr+A1+gapA+A2+B1+gapB+B2+C1+gapC+C2+D1+gapD+D2
tail2=bytes(range(0x50,0x60))
print(f"prefix {len(prefix)}")
# rep3 long sweep
for L in [9,10,12,16,20,24,32]:
    Dt=20; pos=len(prefix)
    # candidate must be within prefix: pos-Dt+L <= len(prefix)? pos-Dt=164, +32=196 >184. For large L, candidate extends beyond prefix into test region itself (overlapping). To avoid overlap, need longer prefix or shorter L.
    # For L>20, candidate would overlap test. Instead, extend prefix with filler to allow longer candidate? Simpler: cap L to 20 (164+20=184 exactly). For larger L, use different Dt? For Dt20, max non-overlapping L=20.
    # Let's cap at 20, and for larger, note overlap.
    if pos-Dt+L>len(prefix):
        print(f"L={L} SKIP overlap (need longer prefix)")
        continue
    cand=prefix[pos-Dt:pos-Dt+L]
    data=prefix+cand+tail2
    tag=f"R3L{L}"
    open(f"in_{tag}.bin",'wb').write(data)
    subprocess.run([H,"encode","0xE05",f"in_{tag}.bin",f"out_{tag}.bin"],capture_output=True)
    blocks=decode_block(f"out_{tag}.bin")
    if len(blocks)!=1 or blocks[0].get("type")!="comp" or not blocks[0]["ok"]:
        print(f"L={L} RAW/HUFFMAN {(blocks[0].get('type') if blocks else 'none')}"); continue
    bl=blocks[0]; infos=replay(bl)
    test_start=pos; test_end=pos+L
    found=[]
    for inf in infos:
        mr=inf["match_range"]; lr=inf["lit_range"]
        if mr[0]<=test_start and test_end<=mr[1]:
            found.append(f"MATCH tok{inf['i']}=0x{inf['tok']:02x} D={inf['D']} new={inf['new']} rep={inf['rep']} mlen={inf['match_len']}")
        elif lr[0]<=test_start and test_end<=lr[1]:
            found.append(f"LIT tok{inf['i']}=0x{inf['tok']:02x}")
    print(f"L={L} {' | '.join(found) if found else 'SPLIT/OTHER'} toks={' '.join(f'{t:02x}' for t in bl['subs']['tok'])} df={bl['dist_full']}")
# rep0 control
print("\n=== rep0 control Dt=32 ===")
for L in [2,3,4]:
    Dt=32; pos=len(prefix); cand=prefix[pos-Dt:pos-Dt+L]
    data=prefix+cand+tail2
    tag=f"R0L{L}"
    open(f"in_{tag}.bin",'wb').write(data)
    subprocess.run([H,"encode","0xE05",f"in_{tag}.bin",f"out_{tag}.bin"],capture_output=True)
    blocks=decode_block(f"out_{tag}.bin")
    bl=blocks[0]
    if bl.get("type")!="comp" or not bl["ok"]:
        print(f"L={L} RAW/HUFF"); continue
    infos=replay(bl)
    test_start=pos; test_end=pos+L
    found=[]
    for inf in infos:
        mr=inf["match_range"]; lr=inf["lit_range"]
        if mr[0]<=test_start and test_end<=mr[1]:
            found.append(f"MATCH tok{inf['i']}=0x{inf['tok']:02x} D={inf['D']} new={inf['new']} rep={inf['rep']} mlen={inf['match_len']}")
        elif lr[0]<=test_start and test_end<=lr[1]:
            found.append(f"LIT tok{inf['i']}=0x{inf['tok']:02x}")
    print(f"L={L} {' | '.join(found) if found else 'SPLIT'} toks={' '.join(f'{t:02x}' for t in bl['subs']['tok'])} df={bl['dist_full']}")
