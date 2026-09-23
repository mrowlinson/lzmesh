#!/usr/bin/env python3
"""parse_block.py — LZMESH container+footer+RAW/REPEAT parser with lane suffix decode.
Covers S2.1-S2.8, S3.1-S3.3, S3.9-S3.12 for all-RAW/REPEAT blocks.
HUFFMAN blocks: header only.
Usage: parse_block.py <encoded.bin>
"""
import struct, sys

def u16(b, o): return b[o] | (b[o+1]<<8)
def u32(b, o): return b[o] | (b[o+1]<<8) | (b[o+2]<<16) | (b[o+3]<<24)

MODE = {0:"RAW",1:"REPEAT",2:"HUFFMAN"}

def parse_token(tok):
    lit_short = (tok>>6)&3
    new_dist = (tok>>5)&1
    if new_dist:
        return {"tok":tok,"lit_short":lit_short,"new_dist":1,"len_short":tok&0x1F,"len_limit":31,"rep":None}
    else:
        return {"tok":tok,"lit_short":lit_short,"new_dist":0,"len_short":tok&7,"len_limit":7,"rep":(tok>>3)&3}

def decode_len_walk(short, escape, lb, cur):
    if short != escape: return short, cur, []
    if cur >= len(lb): return None, cur, ["TRUNC"]
    extra = lb[cur]; cur+=1; used=[extra]
    if extra == 255:
        if cur+4 > len(lb): return None, cur, ["TRUNC32"]
        extra = u32(lb, cur); cur+=4; used.append(extra)
    return escape+extra, cur, used

def parse_lanes(bs):
    n=len(bs)
    if n==0: return (b"",[0]*8,[0]*8,None)
    ib=bs[-1]>>3
    if not (1<=ib<=23): return None
    isize=max(4,(7*ib+12)//8)
    if n<=isize: return None
    psize=n-isize
    payload=bs[:psize]
    lens=[]
    for i in range(7):
        bit=i*ib; off=psize+(bit//8)
        if off+4>len(bs):
            buf=bs[off:]+b"\x00"*4
            v=struct.unpack_from('<I',buf,0)[0]
        else:
            v=struct.unpack_from('<I',bs,off)[0]
        lens.append((v>>(bit%8)) & ((1<<ib)-1))
    lens.append(psize-sum(lens))
    starts=[]; acc=0
    for i in range(8):
        starts.append(acc); acc+=lens[i]
    return (payload,lens,starts,ib)

def read_suffixes(payload, lens, starts, syms):
    bitpos=[0]*8; out=[]
    for i,sym in enumerate(syms):
        sb=(sym>>3)&0x1F; low3=sym&7
        if sb==0:
            out.append((0,(8<<0)+low3-7)); continue
        lane=i%8; L=lens[lane]; S=starts[lane]
        lb=payload[S:S+L] if L>0 else b""
        val=0
        for k in range(sb):
            ab=bitpos[lane]+k; bi=ab//8; ii=ab%8
            if bi>=len(lb): return None
            val|=(((lb[bi]>>ii)&1)<<k)
        bitpos[lane]+=sb
        out.append((val,(8<<sb)+low3+8*val-7))
    return out

def walk(path):
    b = open(path,'rb').read()
    print(f"file={path} size={len(b)}")
    if not b: print("empty"); return
    pos=0; bi=0; total=0
    while True:
        if pos>=len(b): print(f"  END-OF-BUFFER no term pos={pos}"); break
        tag=b[pos]
        if tag==0xFF:
            print(f"  pos={pos}: END total_dec={total} trailing={len(b)-pos-1}"); break
        elif tag==0x00:
            if pos+5>len(b): print("  trunc raw"); break
            ds=u32(b,pos+1)
            print(f"  block{bi} pos={pos} RAW ds={ds} len={5+ds}")
            total+=ds; pos+=5+ds; bi+=1
        elif tag==0x01:
            if pos+9>len(b): print("  trunc comp"); break
            ds=u32(b,pos+1); bo=u16(b,pos+5); fo=u16(b,pos+7)
            print(f"  block{bi} pos={pos} COMP ds={ds} bo={bo} fo={fo} len={fo+10}")
            total+=ds
            fbase=pos+fo
            if fbase+10>len(b): print("  trunc footer"); break
            flags=u16(b,fbase); tc=u16(b,fbase+2); lc=u16(b,fbase+4); litc=u16(b,fbase+6); dc=u16(b,fbase+8)
            ml=flags&7; mt=(flags>>3)&7; mlen=(flags>>6)&7; md=(flags>>9)&7; res=(flags>>12)&15
            print(f"    flags=0x{flags:04x} res={res} L={MODE.get(ml,ml)} T={MODE.get(mt,mt)} Len={MODE.get(mlen,mlen)} D={MODE.get(md,md)}")
            print(f"    counts tok={tc} len={lc} lit={litc} dist={dc}")
            bytereg=b[pos+9:pos+bo]
            print(f"    byte_region len={len(bytereg)} {bytereg[:64].hex(' ')}")
            bs=b[pos+bo:pos+fo]
            print(f"    bitstream len={len(bs)}",end="")
            laneinfo=None
            if len(bs):
                laneinfo=parse_lanes(bs)
                if laneinfo: print(f" ib={laneinfo[3]} lens={laneinfo[1]} payload={laneinfo[0].hex(' ')}")
                else: print(" LANE-PARSE-FAIL")
            else: print(" EMPTY")
            cur=0; subs={}
            for name,count,mode in [("lit",litc,ml),("tok",tc,mt),("len",lc,mlen),("dist",dc,md)]:
                if mode==0:
                    subs[name]=bytereg[cur:cur+count]; cur+=count
                    print(f"    {name}: RAW {count} {subs[name][:64].hex(' ')}")
                elif mode==1:
                    if count==0: subs[name]=b""; print(f"    {name}: REPEAT 0")
                    else:
                        v=bytereg[cur:cur+1]; cur+=1; subs[name]=v*count
                        print(f"    {name}: REPEAT {count} val={v.hex()} {subs[name][:64].hex(' ')}")
                elif mode==2: subs[name]=None; print(f"    {name}: HUFFMAN {count}")
                else: subs[name]=None; print(f"    {name}: RESERVED {mode}")
            print(f"    byte_cursor={cur}/{len(bytereg)}")
            # suffix decode if all RAW/REPEAT and dist available
            dist_full=None
            if subs.get("dist") is not None and all(m in (0,1) for m in (ml,mt,mlen,md)):
                syms=list(subs["dist"])
                if any(((s>>3)&0x1F)>0 for s in syms):
                    if laneinfo is None:
                        print("    suffix: need lanes but bitstream empty/parse-fail")
                    else:
                        payload,lens,starts,ib=laneinfo
                        r=read_suffixes(payload,lens,starts,syms)
                        if r is None: print("    suffix: READ-FAIL")
                        else:
                            dist_full=[d for _,d in r]
                            print(f"    dist_full: {dist_full} suffixes={[s for s,_ in r]}")
                else:
                    dist_full=[(8+(s&7)-7) for s in syms]
                    print(f"    dist_full (sb0 only): {dist_full}")
            # replay
            if subs.get("tok") is not None and subs.get("len") is not None:
                toks=subs["tok"]; lensb=subs["len"]
                lcur=0; dcur=0; recent=[1,1,1,1]
                print(f"    replay init {recent}:")
                for i,t in enumerate(toks):
                    p=parse_token(t)
                    lr,lcur2,u1=decode_len_walk(p["lit_short"],3,lensb,lcur)
                    mc,lcur3,u2=decode_len_walk(p["len_short"],p["len_limit"],lensb,lcur2)
                    mlen=(mc+2) if mc is not None else None
                    if p["new_dist"]:
                        if dist_full is not None and dcur<len(dist_full):
                            dval=dist_full[dcur]; dcur+=1
                            dstr=f"new D={dval}"
                        elif subs.get("dist") is not None and dcur<len(subs["dist"]):
                            sym=subs["dist"][dcur]; dcur+=1; sb=(sym>>3)&0x1F
                            if sb==0: dval=(8+(sym&7)-7); dstr=f"new D={dval} sym=0x{sym:02x}"
                            else: dval=None; dstr=f"new sym=0x{sym:02x} NEED-SUF"
                        else: dval=None; dstr="TRUNC/HUFF-DIST"
                    else:
                        dval=recent[p["rep"]]; dstr=f"rep{p['rep']} D={dval}"
                    print(f"      tok[{i}]=0x{t:02x} lit_s={p['lit_short']} new={p['new_dist']} rep={p['rep']} len_s={p['len_short']} -> lit={lr} mlen={mlen} {dstr} len_used={u1+u2}")
                    if dval is not None:
                        sel=4 if p["new_dist"] else p["rep"]
                        d=dval if p["new_dist"] else recent[sel]
                        for j in range(min(sel,3),0,-1): recent[j]=recent[j-1]
                        recent[0]=d
                    lcur=lcur3
                print(f"    end recent={recent} lcur={lcur}/{len(lensb)} dcur={dcur} litlen={len(subs['lit']) if subs.get('lit') is not None else '?'}")
                if subs.get("lit") is not None: print(f"    lit: {subs['lit'][:128].hex(' ')}")
            pos+=fo+10; bi+=1
        else: print(f"  pos={pos}: BADTAG 0x{tag:02x}"); break

if __name__=="__main__": walk(sys.argv[1])
