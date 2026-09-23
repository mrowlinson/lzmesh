#!/usr/bin/env python3
"""tune_rep.py — systematic ABn+sep+ABk to get rep len 1,2,4,5."""
import os, struct, subprocess
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC=os.path.join(G,"mesh_enc")

def enc(payload, algo="e05"):
    open(os.path.join(G,"_tr_in.bin"),'wb').write(payload)
    out=os.path.join(G,"_tr_out.lz")
    p=subprocess.run([ENC,algo,os.path.join(G,"_tr_in.bin"),out],capture_output=True,text=True)
    return open(out,'rb').read()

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
    lc=list(lens) if lens else []; cur=0; tot=1; det=[]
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
        det.append((t,ls,new,short,mc,mc+2,lr)); tot+=lr+mc+2
    return tot,det

# reproduce trial274 first
payload=b"VWXYZ"*20+b"Z"*6
for extra_z in [4,5,6,7,8,10,12]:
    p=b"VWXYZ"*20+b"Z"*extra_z
    data=enc(p)
    if data[0]!=0x01: print(f"Z{extra_z} RAW"); continue
    (ds0,)=struct.unpack_from('<I',data,1); (fo0,)=struct.unpack_from('<H',data,7)
    if fo0+10+1!=len(data): print(f"Z{extra_z} multi"); continue
    ds,tok_c,len_c,lit_c,dist_c,modes,toks,lens=parse1(data)
    tot,det=replay(ds,toks,lens)
    print(f"Z{extra_z} ds={ds} toks={toks.hex(' ') if toks else '?'} lens={lens.hex(' ') if lens else '()'} {'OK' if tot==ds else 'OVER+'+str(tot-ds)} {[(f'0x{t:02x}',ls,'N' if new else f'R{(t>>3)&3}',short,mc,ml,lr) for (t,ls,new,short,mc,ml,lr) in det]}")

print()
for k in [3,4,5,6,7,9,11]:
    for sep in [b"CD",b"C",b"CDE",b"Q"]:
        payload=b"AB"*50+sep+b"AB"*k
        data=enc(payload)
        if data[0]!=0x01: continue
        (ds0,)=struct.unpack_from('<I',data,1); (fo0,)=struct.unpack_from('<H',data,7)
        if fo0+10+1!=len(data): continue
        ds,tok_c,len_c,lit_c,dist_c,modes,toks,lens=parse1(data)
        if toks is None: continue
        tot,det=replay(ds,toks,lens)
        # look for rep direct 1,2,4,5
        for (t,ls,new,short,mc,ml,lr) in det:
            if not new and short in (1,2,4,5) and mc==short and tot==ds:
                print(f"HIT k={k} sep={sep} tok=0x{t:02x} short={short} ml={ml} ds={ds} toks={toks.hex(' ')} lens={lens.hex(' ')}")
