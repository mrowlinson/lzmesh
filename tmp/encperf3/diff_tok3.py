#!/usr/bin/env python3
"""diff_tok3.py — own first-diverging-token diff (E05 vs E09).
usage: diff_tok3.py <e05.bin> <e09.bin>
prints per-block first diff + class guess (M1 lr+1 / M2 same-lr-diff-d / OTHER).
"""
import sys
sys.path.insert(0, "/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/encperf3")
from hdec3 import decode_block_symbols, u16le, u32le

def block_list(src):
    n=len(src); pos=0; out=[]
    while True:
        if pos>=n: break
        t=src[pos]
        if t==0xFF: break
        if t==0x00:
            ds=u32le(src,pos+1); out.append(("RAW",pos,ds,5+ds)); pos+=5+ds
        elif t==0x01:
            ds=u32le(src,pos+1); fo=u16le(src,pos+7); out.append(("COMP",pos,ds,fo+10)); pos+=fo+10
        else: break
    return out

def tokens_of(src, pos):
    D=decode_block_symbols(src,pos)
    P=D['P']; lits,toks,lb,dis=D['lits'],D['toks'],D['lb'],D['dis']
    # expand to (raw,lr,d,len,nd,dsrc) with local recent starting [1,1,1,1]?
    # NOTE: recent persists across blocks stream-wide; for per-block diff we need stream recent.
    # caller handles stream replay; here return raw streams only.
    return D

def expand_stream(src):
    """Returns list per COMP block of token rows (raw,lr,d,len,nd,dsrc). Handles stream recent."""
    blks=block_list(src)
    recent=[1,1,1,1]
    out=[]
    for kind,pos,ds,bl in blks:
        if kind=="RAW":
            out.append((kind,pos,ds,[]))
            continue
        D=decode_block_symbols(src,pos)
        lits,toks,lb,dis=D['lits'],D['toks'],D['lb'],D['dis']
        rows=[]
        lb_cur=0; dis_cur=0
        def dec_len(short,esc):
            nonlocal lb_cur
            if short!=esc: return short
            e=lb[lb_cur]; lb_cur+=1
            if e==255:
                v=lb[lb_cur]|(lb[lb_cur+1]<<8)|(lb[lb_cur+2]<<16)|(lb[lb_cur+3]<<24)
                lb_cur+=4; e=v
            return esc+e
        for t in toks:
            lr_s=(t>>6)&3; nd=(t>>5)&1
            if nd==0: rep=(t>>3)&3; ls=t&7; lim=7
            else: rep=None; ls=t&31; lim=31
            lrun=dec_len(lr_s,3); mcode=dec_len(ls,lim); mlen=mcode+2
            if nd: d=dis[dis_cur]; dis_cur+=1; sel=4; dsrc=f"ND{dis_cur-1}"
            else: d=recent[rep]; sel=rep; dsrc=f"rep{rep}"
            for j in range(min(sel,3),0,-1): recent[j]=recent[j-1]
            recent[0]=d
            rows.append((t,lrun,d,mlen,nd,dsrc))
        out.append((kind,pos,ds,rows))
    return out

def main(a,b):
    sa=open(a,'rb').read(); sb=open(b,'rb').read()
    A=expand_stream(sa); B=expand_stream(sb)
    print(f"blocks E05={len(A)} E09={len(B)} sizes {len(sa)}v{len(sb)}")
    nb=min(len(A),len(B))
    for bi in range(nb):
        ka,pa,da,ra=A[bi]; kb,pb,db,rb=B[bi]
        struct_note=""
        if ka!=kb or da!=db:
            struct_note=f" [SPLIT-SHIFT {ka}{da} vs {kb}{db}]"
        if ka=="RAW" or kb=="RAW":
            if ka!=kb:
                print(f"blk{bi} STRUCT {ka}{da} vs {kb}{db} (raw/comp shift)")
                continue
            print(f"blk{bi} RAW ds={da} SAME-STRUCT")
            continue
        if len(ra)!=len(rb):
            print(f"blk{bi} ds={da} ntok {len(ra)}v{len(rb)}{struct_note}",end=" ")
        else:
            print(f"blk{bi} ds={da} ntok={len(ra)}{struct_note}",end=" ")
        # find first diff
        fd=None
        for i in range(min(len(ra),len(rb))):
            if ra[i]!=rb[i]:
                fd=i; break
        if fd is None and len(ra)!=len(rb):
            fd=min(len(ra),len(rb))
        if fd is None:
            print("IDENT-TOKENS")
            continue
        ta,la,da2,ma,na,sa2=ra[fd] if fd<len(ra) else (None,)*6
        tb,lb2,db2,mb,nb2,sb2=rb[fd] if fd<len(rb) else (None,)*6
        cls="OTHER"
        if ta is not None and tb is not None:
            if lb2==la+1: cls="M1-cand(p+1 deferral)"
            elif lb2==la and db2!=da2: cls="M2-cand(first-hit)"
            elif lb2==la+2: cls="P2-cand(p+2 deferral)"
            elif lb2==la and db2==da2 and mb!=ma: cls="LENONLY"
        print(f"firstdiff t{fd}/{len(ra)}v{len(rb)} E05 raw=0x{ta:02x} lr={la} {sa2} d={da2} len={ma} | E09 raw=0x{tb:02x} lr={lb2} {sb2} d={db2} len={mb} class={cls}")

if __name__=="__main__":
    main(sys.argv[1],sys.argv[2])
