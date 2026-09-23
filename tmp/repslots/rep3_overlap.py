#!/usr/bin/env python3
"""rep3_overlap.py — rep3 Dt20 L32 overlapping (period 20)"""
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
        if tag==0x00: ds=u32(b,pos+1); bls.append({"type":"raw"}); pos+=5+ds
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
            bls.append({"type":"comp","ds":ds,"ok":ok,"subs":subs,"dist_full":df,"tc":tc})
            pos+=fo+10
        else: break
    return bls

hdr=bytes(range(0xF0,0x100))
A1=bytes(range(0x00,0x10)); gapA=bytes(range(0xE0,0xE4)); A2=A1
B1=bytes(range(0x10,0x20)); gapB=bytes(range(0xE4,0xEC)); B2=B1
C1=bytes(range(0x20,0x30)); gapC=bytes(range(0xD0,0xDC)); C2=C1
D1=bytes(range(0x30,0x40)); gapD=bytes(range(0xC0,0xD0)); D2=D1
prefix=hdr+A1+gapA+A2+B1+gapB+B2+C1+gapC+C2+D1+gapD+D2
tail2=bytes(range(0x50,0x60))
Dt=20; L=32; pos=len(prefix)
# overlapping: test[0:20]=prefix[164:184], test[20:32]=test[0:12]
P=prefix[pos-Dt:pos]  # 20 bytes: 164-183
assert len(P)==20
test=P+P[:12]
assert len(test)==32
print(f"P={P.hex(' ')}")
print(f"test={test.hex(' ')}")
data=prefix+test+tail2
open("in_R3L32.bin",'wb').write(data)
r=subprocess.run([H,"encode","0xE05","in_R3L32.bin","out_R3L32.bin"],capture_output=True,text=True)
print(r.stderr.strip())
bls=dec_block("out_R3L32.bin")
print(f"blocks={len(bls)} type={bls[0].get('type')} ok={bls[0].get('ok') if bls else None}")
if bls and bls[0].get("type")=="comp" and bls[0]["ok"]:
    bl=bls[0]
    print(f"toks={' '.join(f'{t:02x}' for t in bl['subs']['tok'])} df={bl['dist_full']}")
    # replay quick to find test coverage
    toks=bl["subs"]["tok"]; lensb=bl["subs"]["len"]; df=bl["dist_full"]; ds=bl["ds"]
    outpos=1; recent=[1,1,1,1]; lcur=0; dcur=0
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
        mark=""
        if ms<=pos and pos+32<=me: mark=" <-- TEST-MATCH"
        elif ls<=pos and pos+32<=le: mark=" <-- TEST-LIT"
        print(f"tok{i}=0x{t:02x} new={p['new']} rep={p['rep']} lit={lr} mlen={mlen} D={D} litR=({ls},{le}) matchR=({ms},{me}){mark}")
        sel=4 if p["new"] else p["rep"]
        d=D if p["new"] else recent[sel]
        for j in range(min(sel,3),0,-1): recent[j]=recent[j-1]
        recent[0]=d
        if outpos>=ds: break
