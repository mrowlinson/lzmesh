#!/usr/bin/env python3
"""probe_tail.py — solve short-tail accounting."""
import os, struct, subprocess
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC=os.path.join(G,"mesh_enc")

def enc(payload):
    open(os.path.join(G,"_tt_in.bin"),'wb').write(payload)
    out=os.path.join(G,"_tt_out.lz")
    p=subprocess.run([ENC,"e05",os.path.join(G,"_tt_in.bin"),out],capture_output=True,text=True)
    return open(out,'rb').read(), p.stdout.strip()

def parse1(data):
    assert data[0]==0x01
    (ds,)=struct.unpack_from('<I',data,1); (bo,)=struct.unpack_from('<H',data,5); (fo,)=struct.unpack_from('<H',data,7)
    (flags,tok_c,len_c,lit_c,dist_c)=struct.unpack_from('<HHHHH',data,fo)
    modes=[(flags>>0)&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
    bytereg=data[9:bo]
    cur=0; parts={}
    for i,(nm,c) in enumerate([("lit",lit_c),("tok",tok_c),("len",len_c),("dist",dist_c)]):
        m=modes[i]
        if m==0: parts[nm]=bytereg[cur:cur+c]; cur+=c
        elif m==1:
            parts[nm]=b"" if c==0 else bytereg[cur:cur+1]; cur+=0 if c==0 else 1
        else: parts[nm]=None
    # expand repeats
    toks = parts['tok']*tok_c if modes[1]==1 and parts['tok'] else parts['tok']
    lens = parts['len']*len_c if modes[2]==1 and parts['len'] else parts['len']
    return ds,tok_c,len_c,lit_c,dist_c,modes,toks,lens,parts['lit']

for tail in [1,2,3,4,5,6,7,8,9,10,15,20]:
    payload=b"A"*100+b"B"*tail
    data,info=enc(payload)
    if data[0]!=0x01:
        print(f"tail={tail} RAW {info}"); continue
    ds,tok_c,len_c,lit_c,dist_c,modes,toks,lens,lit = parse1(data)
    toks_h=toks.hex(' ') if toks else "?"
    lens_h=lens.hex(' ') if lens else "(none)"
    # try replay: first1 + sum(lit_runs) + sum(matches) = ?
    # decode per hypothesis: lit_run = short if !=3 else 3+extra; match_code = short if !=esc else esc+extra; match_len=mc+2
    # length cursor: for each token in order, if lit escape consume one extra (or 5 if ff), then if match escape consume
    # simulate
    try:
        lc=list(lens) if lens else []
        cur=0
        total_lit=1  # first
        total_match=0
        detail=[]
        for t in toks:
            ls=(t>>6)&3; new=(t>>5)&1
            if new: esc=31; short=t&0x1f
            else: esc=7; short=t&7
            # lit
            if ls!=3: lr=ls
            else:
                if cur>=len(lc): lr="OVER"
                else:
                    e=lc[cur]; cur+=1
                    if e==255:
                        u=lc[cur]|(lc[cur+1]<<8)|(lc[cur+2]<<16)|(lc[cur+3]<<24); cur+=4; e=u
                    lr=3+e
            # match
            if short!=esc: mc=short
            else:
                if cur>=len(lc): mc="OVER"
                else:
                    e=lc[cur]; cur+=1
                    if e==255:
                        u=lc[cur]|(lc[cur+1]<<8)|(lc[cur+2]<<16)|(lc[cur+3]<<24); cur+=4; e=u
                    mc=esc+e
            ml=mc+2 if isinstance(mc,int) else "?"
            detail.append(f"lit{lr}/mc{mc}/ml{ml}")
            if isinstance(lr,int): total_lit+=lr  # first already counted? actually first is separate, tokens' lits add
            # wait: first lit is literals[0], tokens' lits are additional. total_lit should be 1 + sum(lr)? But lit_c should equal 1+sum? Let's compute
            if isinstance(ml,int): total_match+=ml
        # total output per hypothesis = 1 (first) + sum(lr) + sum(ml)? But first is part of lit_c, tokens' lits are rest. So total = 1+sum(lr)+sum(ml)
        # Actually total_lit above =1+sum(lr). total output = total_lit + total_match
        tot = total_lit+total_match
        print(f"tail={tail} ds={ds} lit_c={lit_c} toks=[{toks_h}] lens=[{lens_h}] replay lits={total_lit} matchs={total_match} tot={tot} {'OK' if tot==ds else 'MISMATCH'} detail={detail} cur={cur}/{len(lc)}")
    except Exception as e:
        print(f"tail={tail} ds={ds} toks=[{toks_h}] lens=[{lens_h}] EXC {e}")
