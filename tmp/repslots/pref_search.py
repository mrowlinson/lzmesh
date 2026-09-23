#!/usr/bin/env python3
"""pref_search.py — rep preference: same match in two slots, which wins?
Strategy: modified gapD for equality + separator to break backward extension.
Try rep0 vs rep1 (Dt 32 vs 28) and rep1 vs rep2 (28 vs 24), L=4.
"""
import subprocess
H="./repslots_probe"
def u16(b,o): return b[o]|(b[o+1]<<8)
def u32(b,o): return b[o]|(b[o+1]<<8)|(b[o+2]<<16)|(b[o+3]<<24)
def pt(t):
    ls=(t>>6)&3; nd=(t>>5)&1
    return {"lit_short":ls,"new":nd,"len_short":t&0x1F if nd else t&7,"limit":31 if nd else 7,"rep":None if nd else (t>>3)&3,"tok":t}
def parse_lanes(bs):
    import struct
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
def read_suf(p,l,s,syms):
    bp=[0]*8; out=[]
    for i,x in enumerate(syms):
        sb=(x>>3)&0x1F; lo=x&7
        if sb==0: out.append((0,8+lo-7)); continue
        lane=i%8; L=l[lane]; S=s[lane]; lb=p[S:S+L] if L>0 else b""; v=0
        for k in range(sb):
            ab=bp[lane]+k; bi=ab//8; ii=ab%8
            if bi>=len(lb): return None
            v|=(((lb[bi]>>ii)&1)<<k)
        bp[lane]+=sb; out.append((v,(8<<sb)+lo+8*v-7))
    return out
def dec_block(path):
    b=open(path,'rb').read(); pos=0; bls=[]
    while True:
        if pos>=len(b): break
        tag=b[pos]
        if tag==0xFF: break
        if tag==0x00: ds=u32(b,pos+1); bls.append({"type":"raw","ds":ds}); pos+=5+ds
        elif tag==0x01:
            ds=u32(b,pos+1); bo=u16(b,pos+5); fo=u16(b,pos+7)
            fb=pos+fo; fl=u16(b,fb); tc=u16(b,fb+2); lc=u16(b,fb+4); litc=u16(b,fb+6); dc=u16(b,fb+8)
            ml=fl&7; mt=(fl>>3)&7; mlen=(fl>>6)&7; md=(fl>>9)&7
            br=b[pos+9:pos+bo]; bs=b[pos+bo:pos+fo]
            cur=0; subs={}; ok=True
            for nm,cnt,mo in [("lit",litc,ml),("tok",tc,mt),("len",lc,mlen),("dist",dc,md)]:
                if mo==0: subs[nm]=br[cur:cur+cnt]; cur+=cnt
                elif mo==1:
                    subs[nm]=b"" if cnt==0 else br[cur:cur+1]*cnt; cur+=0 if cnt==0 else 1
                else: ok=False; subs[nm]=None
            df=None
            if ok and subs["dist"] is not None:
                sy=list(subs["dist"])
                if any(((x>>3)&0x1F)>0 for x in sy):
                    li=parse_lanes(bs)
                    if li: r=read_suf(li[0],li[1],li[2],sy); df=[d for _,d in r] if r else None
                else: df=[8+(x&7)-7 for x in sy]
            bls.append({"type":"comp","ds":ds,"ok":ok,"subs":subs,"dist_full":df})
            pos+=fo+10
        else: break
    return bls
def replay(bl):
    toks=bl["subs"]["tok"]; lensb=bl["subs"]["len"]; df=bl["dist_full"]
    ds=bl["ds"]; outpos=1; recent=[1,1,1,1]; lcur=0; dcur=0; infos=[]
    for i,t in enumerate(toks):
        p=pt(t)
        if p["lit_short"]!=3: lr=p["lit_short"]
        else:
            e=lensb[lcur]; lcur+=1
            if e==255: e=u32(lensb,lcur); lcur+=4
            lr=3+e
        if p["len_short"]!=p["limit"]: mc=p["len_short"]
        else:
            e=lensb[lcur]; lcur+=1
            if e==255: e=u32(lensb,lcur); lcur+=4
            mc=p["limit"]+e
        mlen=mc+2
        D=df[dcur] if p["new"] else recent[p["rep"]]
        if p["new"]: dcur+=1
        ls=outpos; le=min(outpos+lr,ds)
        if le>=ds: ms=me=le; outpos=le
        else: ms=outpos+lr; me=min(ms+mlen,ds); outpos=me
        infos.append({"i":i,"tok":t,"new":p["new"],"rep":p["rep"],"lit_run":lr,"match_len":mlen,"D":D,
            "lit_range":(ls,le),"match_range":(ms,me),"recent_before":list(recent)})
        sel=4 if p["new"] else p["rep"]
        d=D if p["new"] else recent[sel]
        for j in range(min(sel,3),0,-1): recent[j]=recent[j-1]
        recent[0]=d
        if outpos>=ds: break
    return infos
def match_len_at(data, pos, D, maxl=32):
    if D<=0 or D>pos: return 0
    n=0
    while n<maxl and pos+n<len(data) and data[pos+n]==data[pos-D+n]:
        n+=1
    return n

def build_base(gapD_mod=None):
    hdr=bytes(range(0xF0,0x100))
    A1=bytes(range(0x00,0x10)); gapA=bytes(range(0xE0,0xE4)); A2=A1
    B1=bytes(range(0x10,0x20)); gapB=bytes(range(0xE4,0xEC)); B2=B1
    C1=bytes(range(0x20,0x30)); gapC=bytes(range(0xD0,0xDC)); C2=C1
    D1=bytes(range(0x30,0x40))
    gapDOrig=list(range(0xC0,0xD0))
    if gapD_mod:
        for idx,val in gapD_mod.items(): gapDOrig[idx]=val
    gapD=bytes(gapDOrig)
    D2=D1
    prefix=hdr+A1+gapA+A2+B1+gapB+B2+C1+gapC+C2+D1+gapD+D2
    return prefix

def try_pref(name, gapD_mod, DtA, DtB, L=4):
    prefix=build_base(gapD_mod)
    sep=b"\x99"
    test_pos=len(prefix)+1
    # candidates must be equal for valid pref test; construct test from DtA candidate
    candA=prefix[test_pos-DtA:test_pos-DtA+L]
    candB=prefix[test_pos-DtB:test_pos-DtB+L]
    print(f"\n[{name}] gapD_mod={gapD_mod} DtA={DtA} DtB={DtB} L={L} test_pos={test_pos}")
    print(f"  candA@{test_pos-DtA}={candA.hex(' ')} candB@{test_pos-DtB}={candB.hex(' ')} equal={candA==candB}")
    if candA!=candB:
        print("  SKIP not equal"); return
    # check backward extension: preceding bytes
    pre_test=sep[0]
    preA=prefix[test_pos-DtA-1] if test_pos-DtA-1>=0 else None
    preB=prefix[test_pos-DtB-1] if test_pos-DtB-1>=0 else None
    print(f"  pre_test=0x{pre_test:02x} preA=0x{preA:02x} preB=0x{preB:02x} back_ext_A={pre_test==preA} B={pre_test==preB}")
    # check no extension forward: next byte after test vs after candidates
    tail2=bytes(range(0x50,0x60))
    next_test=tail2[0]
    # candidate continuation within prefix (if within) or test itself? for L=4, candidate+4 within prefix? test_pos-DtA+L < len(prefix)? 185-32+4=157 <184 yes, 185-28+4=161 <184 yes. So within prefix.
    nextA=prefix[test_pos-DtA+L]
    nextB=prefix[test_pos-DtB+L]
    print(f"  next_test=0x{next_test:02x} nextA=0x{nextA:02x} nextB=0x{nextB:02x} ext_A={next_test==nextA} B={next_test==nextB}")
    test=candA
    data=prefix+sep+test+tail2
    open(f"in_{name}.bin",'wb').write(data)
    subprocess.run([H,"encode","0xE05",f"in_{name}.bin",f"out_{name}.bin"],capture_output=True)
    bls=dec_block(f"out_{name}.bin")
    if not bls or bls[0].get("type")!="comp" or not bls[0]["ok"]:
        print(f"  RAW/HUFFMAN"); return
    bl=bls[0]
    print(f"  toks={' '.join(f'{t:02x}' for t in bl['subs']['tok'])} df={bl['dist_full']}")
    infos=replay(bl)
    # find test coverage
    te=test_pos+L
    for inf in infos:
        mr=inf["match_range"]; lr=inf["lit_range"]
        cover=""
        if mr[0]<=test_pos and te<=mr[1]: cover="TEST-MATCH"
        elif lr[0]<=test_pos and te<=lr[1]: cover="TEST-LIT"
        elif (lr[0]<te and test_pos<lr[1]) or (mr[0]<te and test_pos<mr[1]): cover="TEST-PARTIAL"
        print(f"   tok{inf['i']}=0x{inf['tok']:02x} new={inf['new']} rep={inf['rep']} lit={inf['lit_run']} mlen={inf['match_len']} D={inf['D']} litR={lr} matchR={mr} recent_before={inf['recent_before']} {cover}")
        if cover=="TEST-MATCH":
            # compute match lens for all rep slots at test_pos using actual input data and recent_before
            rb=inf["recent_before"]
            print(f"    rep match lens at test_pos:")
            for r in range(4):
                ml=match_len_at(data, test_pos, rb[r], maxl=16)
                print(f"      rep{r} D={rb[r]} match_len={ml}")
            # also check fresh? (new_dist would be same D as one of reps? if test matches rep, fresh at same D also matches, but encoder chose rep vs new)
            print(f"    CHOSEN: {'new' if inf['new'] else 'rep'+str(inf['rep'])} D={inf['D']} tok=0x{inf['tok']:02x}")

# rep0(32) vs rep1(28), L4, test_pos=185, need prefix[153:157]==prefix[157:161]
# prefix[153:157] = gapD[1:5] = C1 C2 C3 C4 (orig). Set gapD[5:9] (157-160) = C1 C2 C3 C4.
# gapD indices: 0:152 C0,1:153 C1,2:154 C2,3:155 C3,4:156 C4,5:157 C5->C1,6:158 C6->C2,7:159 C7->C3,8:160 C8->C4
try_pref("PREF01", {5:0xC1,6:0xC2,7:0xC3,8:0xC4}, 32, 28, L=4)
# rep1(28) vs rep2(24): need prefix[157:161]==prefix[161:165]. Orig 157-160=C5 C6 C7 C8, 161-164=C9 CA CB CC. Set 161-164 = C5 C6 C7 C8.
# gapD idx 9:161 C9->C5,10:162 CA->C6,11:163 CB->C7,12:164 CC->C8
try_pref("PREF12", {9:0xC5,10:0xC6,11:0xC7,12:0xC8}, 28, 24, L=4)
