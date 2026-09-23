#!/usr/bin/env python3
"""hunt_direct_all.py — find rep len 1,2,4,5 and new len 0,1,2 direct counted."""
import os, struct, subprocess, random
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC=os.path.join(G,"mesh_enc")

def enc(payload, algo="e05"):
    open(os.path.join(G,"_hd_in.bin"),'wb').write(payload)
    out=os.path.join(G,"_hd_out.lz")
    p=subprocess.run([ENC,algo,os.path.join(G,"_hd_in.bin"),out],capture_output=True,text=True)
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
    lc=list(lens) if lens else []; cur=0; tot=1; det=[]
    for t in toks:
        ls=(t>>6)&3; new=(t>>5)&1
        esc=31 if new else 7; short=(t&0x1f) if new else (t&7)
        if ls!=3: lr=ls
        else:
            if cur>=len(lc): return None
            e=lc[cur]; cur+=1
            if e==255:
                u=lc[cur]|(lc[cur+1]<<8)|(lc[cur+2]<<16)|(lc[cur+3]<<24); cur+=4; e=u
            lr=3+e
        if short!=esc: mc=short
        else:
            if cur>=len(lc): return None
            e=lc[cur]; cur+=1
            if e==255:
                u=lc[cur]|(lc[cur+1]<<8)|(lc[cur+2]<<16)|(lc[cur+3]<<24); cur+=4; e=u
            mc=esc+e
        det.append((t,ls,new,short,mc,mc+2,lr))
        tot+=lr+mc+2
    return tot,det

need_rep={1,2,4,5}
need_new={0,1,2}
found_rep={}
found_new={}
random.seed(2026)
for trial in range(2000):
    # bias toward short second matches: run + sep + short run
    r1=random.randint(30,120)
    seplen=random.randint(0,6)
    r2len=random.randint(3,12)
    c1=chr(random.randint(65,90)); c2=chr(random.randint(65,90))
    while c2==c1: c2=chr(random.randint(65,90))
    sep=bytes(random.randrange(97,123) for _ in range(seplen))
    payload=(c1.encode()*r1)+sep+(c2.encode()*r2len)
    # also sometimes period-based
    if trial%3==0:
        payload=b"MN"*random.randint(20,60)+sep+(b"MN"*random.randint(2,8))
    data,_=enc(payload)
    if not data or data[0]!=0x01: continue
    (ds0,)=struct.unpack_from('<I',data,1); (fo0,)=struct.unpack_from('<H',data,7)
    if fo0+10+1!=len(data): continue
    try: ds,tok_c,len_c,lit_c,dist_c,modes,toks,lens=parse1(data)
    except: continue
    if toks is None or modes[1]==2: continue
    r=replay(ds,toks,lens)
    if not r: continue
    tot,det=r
    if tot!=ds: continue  # counted only
    for (t,ls,new,short,mc,ml,lr) in det:
        if not new and short in need_rep and mc==short and short not in found_rep:
            found_rep[short]=(trial,f"0x{t:02x}",ls,short,ml,payload[:70])
            print(f"REP direct {short} (ml{ml}) trial={trial} tok=0x{t:02x} ls={ls} payload={payload[:70]}")
        if new and short in need_new and mc==short and short not in found_new:
            found_new[short]=(trial,f"0x{t:02x}",ls,short,ml,payload[:70])
            print(f"NEW direct {short} (ml{ml}) trial={trial} tok=0x{t:02x} ls={ls} payload={payload[:70]}")
    if len(found_rep)==len(need_rep) and len(found_new)==len(need_new):
        break
print(f"found_rep={sorted(found_rep)} found_new={sorted(found_new)}")
for k,v in sorted(found_rep.items()): print(f"  rep{k}: {v}")
for k,v in sorted(found_new.items()): print(f"  new{k}: {v}")
