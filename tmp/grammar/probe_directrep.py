#!/usr/bin/env python3
"""probe_directrep.py — hunt rep len_short 1..6 direct (match_len 3..8 counted)."""
import os, struct, subprocess
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC=os.path.join(G,"mesh_enc")

def enc(payload, algo="e05"):
    open(os.path.join(G,"_dr_in.bin"),'wb').write(payload)
    out=os.path.join(G,"_dr_out.lz")
    p=subprocess.run([ENC,algo,os.path.join(G,"_dr_in.bin"),out],capture_output=True,text=True)
    return open(out,'rb').read(), p.stdout.strip()

def parse1(data):
    (ds,)=struct.unpack_from('<I',data,1); (bo,)=struct.unpack_from('<H',data,5); (fo,)=struct.unpack_from('<H',data,7)
    (flags,tok_c,len_c,lit_c,dist_c)=struct.unpack_from('<HHHHH',data,fo)
    modes=[(flags>>0)&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
    bytereg=data[9:bo]
    cur=0; parts={}
    for i,(nm,c) in enumerate([("lit",lit_c),("tok",tok_c),("len",len_c),("dist",dist_c)]):
        m=modes[i]
        if m==0: parts[nm]=bytereg[cur:cur+c]; cur+=c
        elif m==1: parts[nm]=b"" if c==0 else bytereg[cur:cur+1]; cur+=0 if c==0 else 1
        else: parts[nm]=None
    toks = parts['tok']*tok_c if modes[1]==1 and parts['tok'] else parts['tok']
    lens = parts['len']*len_c if modes[2]==1 and parts['len'] else parts['len']
    return ds,tok_c,len_c,lit_c,dist_c,modes,toks,lens

def replay(ds,toks,lens):
    lc=list(lens) if lens else []; cur=0
    tot=1; det=[]
    for t in toks:
        ls=(t>>6)&3; new=(t>>5)&1
        esc=31 if new else 7; short=(t&0x1f) if new else (t&7)
        if ls!=3: lr=ls
        else:
            e=lc[cur]; cur+=1
            if e==255: u=lc[cur]|(lc[cur+1]<<8)|(lc[cur+2]<<16)|(lc[cur+3]<<24); cur+=4; e=u
            lr=3+e
        if short!=esc: mc=short
        else:
            e=lc[cur]; cur+=1
            if e==255: u=lc[cur]|(lc[cur+1]<<8)|(lc[cur+2]<<16)|(lc[cur+3]<<24); cur+=4; e=u
            mc=esc+e
        ml=mc+2; tot+=lr+ml; det.append(f"lit{lr}/ml{ml}")
    return tot,det,cur

tests=[]
# second AB run short, reusing d2
for k in [2,3,4,5,6,8,10]:
    payload=b"AB"*50+b"CD"+b"AB"*k
    tests.append((f"AB50+CD+AB{k} e05",payload,"e05"))
for k in [4,6,8]:
    payload=b"AB"*50+b"CD"+b"AB"*k
    tests.append((f"AB50+CD+AB{k} e01",payload,"e01"))
# tail9 at L1
tests.append(("A100+B9 L1",b"A"*100+b"B"*9,"e01"))
tests.append(("A100+B8 L1",b"A"*100+b"B"*8,"e01"))

for label,payload,algo in tests:
    data,info=enc(payload,algo)
    if data[0]!=0x01:
        print(f"{label} RAW {info}"); continue
    # may be multi-block? assume single for these sizes
    if len(data)>0 and data[0]==0x01:
        # check single block
        (ds,)=struct.unpack_from('<I',data,1); (fo,)=struct.unpack_from('<H',data,7)
        if fo+10+1!=len(data):
            print(f"{label} multi-block? len={len(data)} fo={fo}"); continue
    ds,tok_c,len_c,lit_c,dist_c,modes,toks,lens=parse1(data)
    tot,det,cur=replay(ds,toks,lens)
    print(f"{label} ds={ds} lit_c={lit_c} toks={toks.hex(' ') if toks else '?'} lens={lens.hex(' ') if lens else '(none)'} dist_c={dist_c} modes={modes} replay_tot={tot} {'OK' if tot==ds else 'OVER+'+str(tot-ds) if tot>ds else 'UNDER'} {det}")
