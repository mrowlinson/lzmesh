#!/usr/bin/env python3
"""rep_sweep.py — rep1/2/3 minima sweep L2..8. Isolated disjoint-range design.
prefix 184B -> recent [32,28,24,20]. test L bytes from Dt back. tail2 16B.
records token covering test region.
"""
import subprocess, struct, os, sys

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
        v=struct.unpack_from('<I',buf,0)[0]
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
    """return list of blocks; each comp block dict with toks, lens, lit, dist_full, ds, modes, etc. None if HUFFMAN."""
    b=open(path,'rb').read()
    pos=0; blocks=[]
    while True:
        if pos>=len(b): break
        tag=b[pos]
        if tag==0xFF: break
        if tag==0x00:
            ds=u32(b,pos+1); blocks.append({"type":"raw","ds":ds}); pos+=5+ds
        elif tag==0x01:
            ds=u32(b,pos+1); bo=u16(b,pos+5); fo=u16(b,pos+7)
            fbase=pos+fo
            flags=u16(b,fbase); tc=u16(b,fbase+2); lc=u16(b,fbase+4); litc=u16(b,fbase+6); dc=u16(b,fbase+8)
            ml=flags&7; mt=(flags>>3)&7; mlen=(flags>>6)&7; md=(flags>>9)&7
            bytereg=b[pos+9:pos+bo]; bs=b[pos+bo:pos+fo]
            cur=0; subs={}
            ok=True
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
            blocks.append({"type":"comp","ds":ds,"bo":bo,"fo":fo,"flags":flags,"modes":(ml,mt,mlen,md),
                "tc":tc,"lc":lc,"litc":litc,"dc":dc,"subs":subs,"dist_full":dist_full,"ok":ok,
                "bitstream":bs,"bytereg":bytereg})
            pos+=fo+10
        else: blocks.append({"type":"bad"}); break
    return blocks

def replay(block):
    """replay tokens with output ranges. returns list of token infos with out_start/end, lit_range, match_range, D, etc."""
    toks=block["subs"]["tok"]; lensb=block["subs"]["len"]; df=block["dist_full"]
    if toks is None or lensb is None: return None
    ds=block["ds"]
    # first-byte rule: output pos0 = lit[0]
    outpos=0
    lit_consumed=0
    # check first-byte: if outpos==0, emit 1 literal
    # we track ranges: first-byte covers [0,1)
    infos=[]
    recent=[1,1,1,1]
    lcur=0; dcur=0
    # first byte
    outpos=1; lit_consumed=1
    for i,t in enumerate(toks):
        p=parse_token(t)
        # lit_run
        ls=p["lit_short"]; esc=3
        if ls!=esc: lr=ls; u1=[]
        else:
            if lcur>=len(lensb): return None
            e=lensb[lcur]; lcur+=1; u1=[e]
            if e==255:
                e=u32(lensb,lcur); lcur+=4; u1.append(e)
            lr=esc+e
        # match
        ms=p["len_short"]; lim=p["limit"]
        if ms!=lim: mc=ms; u2=[]
        else:
            if lcur>=len(lensb): return None
            e=lensb[lcur]; lcur+=1; u2=[e]
            if e==255:
                e=u32(lensb,lcur); lcur+=4; u2.append(e)
            mc=lim+e
        mlen=mc+2
        # distance
        if p["new"]:
            if df is None or dcur>=len(df): D=None
            else: D=df[dcur]; dcur+=1
        else: D=recent[p["rep"]]
        # ranges with truncation to ds
        lit_start=outpos
        lit_end=min(outpos+lr, ds)
        # if lit truncated, match truncated to 0? (block filled)
        if lit_end>=ds:
            # block filled within literals; match part dummy
            actual_lit=lit_end-lit_start
            actual_match=0
            match_start=lit_end; match_end=lit_end
            outpos=lit_end
        else:
            outpos_lit=outpos+lr
            match_start=outpos_lit
            match_end=min(outpos_lit+mlen, ds)
            actual_lit=lr; actual_match=match_end-match_start
            outpos=match_end
        infos.append({"i":i,"tok":t,"lit_short":ls,"new":p["new"],"rep":p["rep"],"len_short":ms,
            "lit_run":lr,"match_len":mlen,"D":D,"lit_range":(lit_start,lit_end),
            "match_range":(match_start,match_end),"out_end":outpos,"recent_before":list(recent)})
        # update recent (even if truncated? terminator still updates? use full D)
        if D is not None:
            sel=4 if p["new"] else p["rep"]
            d=D if p["new"] else recent[sel]
            for j in range(min(sel,3),0,-1): recent[j]=recent[j-1]
            recent[0]=d
        if outpos>=ds:
            # remaining tokens? should be none (or would overrun). record but stop?
            # per C21, if tokens remain after fill, reject — but our CLEAN had exactly fill at last token, ok.
            # if more tokens remain, mark.
            if i+1<len(toks):
                infos.append({"truncated_tokens_remain":len(toks)-(i+1)})
            break
    return infos

# build prefix
hdr=bytes(range(0xF0,0x100))
A1=bytes(range(0x00,0x10)); gapA=bytes(range(0xE0,0xE4)); A2=A1
B1=bytes(range(0x10,0x20)); gapB=bytes(range(0xE4,0xEC)); B2=B1
C1=bytes(range(0x20,0x30)); gapC=bytes(range(0xD0,0xDC)); C2=C1
D1=bytes(range(0x30,0x40)); gapD=bytes(range(0xC0,0xD0)); D2=D1
prefix=hdr+A1+gapA+A2+B1+gapB+B2+C1+gapC+C2+D1+gapD+D2
assert len(prefix)==184
tail2=bytes(range(0x50,0x60))
print(f"prefix {len(prefix)} tail2 {len(tail2)}")
# expected recent after setup (from CLEAN): [32,28,24,20]
exp_recent=[32,28,24,20]
for rep_slot in [1,2,3]:
    Dt=exp_recent[rep_slot]
    print(f"\n=== rep{rep_slot} Dt={Dt} ===")
    for L in range(2,9):
        pos=len(prefix)
        cand=prefix[pos-Dt:pos-Dt+L]
        assert len(cand)==L
        data=prefix+cand+tail2
        tag=f"R{rep_slot}L{L}"
        open(f"in_{tag}.bin",'wb').write(data)
        r=subprocess.run([H,"encode","0xE05",f"in_{tag}.bin",f"out_{tag}.bin"],capture_output=True,text=True)
        # decode blocks
        try:
            blocks=decode_block(f"out_{tag}.bin")
        except Exception as e:
            print(f"L={L} DECODE-PARSE-FAIL {e}"); continue
        if len(blocks)!=1 or blocks[0].get("type")!="comp":
            print(f"L={L} blocks={[(bl.get('type'),bl.get('ds')) for bl in blocks]} RAW/BAD (no comp)")
            continue
        bl=blocks[0]
        if not bl["ok"]:
            print(f"L={L} HUFFMAN modes={bl['modes']} counts t={bl['tc']} l={bl['lc']} lit={bl['litc']} d={bl['dc']} SKIP")
            continue
        infos=replay(bl)
        if infos is None:
            print(f"L={L} REPLAY-FAIL"); continue
        # find token(s) covering test region [pos, pos+L)
        test_start=pos; test_end=pos+L
        # build coverage map
        cov=[]
        for inf in infos:
            if "tok" not in inf: continue
            lr=inf["lit_range"]; mr=inf["match_range"]
            # check overlap with test region
            # lit part covers [lr0,lr1), match covers [mr0,mr1)
            lo=max(lr[0],test_start); hi=min(lr[1],test_end)
            mo=max(mr[0],test_start); hi2=min(mr[1],test_end)
            if hi>lo or hi2>mo:
                cov.append((inf, (lo,hi) if hi>lo else None, (mo,hi2) if hi2>mo else None))
        # summarize
        toks_hex=" ".join(f"{t:02x}" for t in bl["subs"]["tok"][:12])
        df=bl["dist_full"]
        if not cov:
            print(f"L={L} NO-COVER toks=[{toks_hex}] df={df} infos={len(infos)}")
            # debug: print infos ranges
            for inf in infos:
                if "tok" in inf: print(f"   tok{inf['i']}=0x{inf['tok']:02x} new={inf['new']} rep={inf['rep']} lit={inf['lit_run']} mlen={inf['match_len']} D={inf['D']} litR={inf['lit_range']} matchR={inf['match_range']}")
            continue
        # detail
        desc=[]
        for inf,litov,matchov in cov:
            part=[]
            if litov: part.append(f"LIT{litov}")
            if matchov: part.append(f"MATCH{matchov} D={inf['D']} {'new' if inf['new'] else 'rep'+str(inf['rep'])} mlen={inf['match_len']}")
            desc.append(f"tok{inf['i']}=0x{inf['tok']:02x}({','.join(part)})")
        # verdict: test fully covered by single match with D==Dt?
        # check if test region exactly equals a match range with D==Dt
        verdict="?"
        if len(cov)==1:
            inf,litov,matchov=cov[0]
            if matchov and matchov==(test_start,test_end) and litov is None:
                if inf["D"]==Dt and not inf["new"]:
                    verdict=f"REP{inf['rep']} MATCH L={L} D={Dt} tok=0x{inf['tok']:02x}"
                elif inf["D"]==Dt and inf["new"]:
                    verdict=f"NEW-DIST MATCH L={L} D={Dt} tok=0x{inf['tok']:02x} (rep NOT used)"
                else:
                    verdict=f"OTHER-MATCH D={inf['D']} new={inf['new']} rep={inf['rep']}"
            elif litov and matchov is None:
                # fully literals? check if litov covers all
                if litov==(test_start,test_end):
                    verdict=f"LITERALS (no match) tok{inf['i']}=0x{inf['tok']:02x}"
                else:
                    verdict=f"PARTIAL-LIT {litov} + ?"
            else:
                verdict=f"MIXED {';'.join(desc)}"
        else:
            verdict=f"SPLIT {';'.join(desc)}"
        print(f"L={L} {verdict} | toks=[{toks_hex}] df={df}")
