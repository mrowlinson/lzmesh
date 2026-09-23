#!/usr/bin/env python3
"""hunt_repidx.py — find rep_index 1/2/3 and rep len 1..5 counted."""
import os, struct, subprocess, random
G="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/grammar"
ENC=os.path.join(G,"mesh_enc")

def enc(payload, algo="e05"):
    open(os.path.join(G,"_hr_in.bin"),'wb').write(payload)
    out=os.path.join(G,"_hr_out.lz")
    p=subprocess.run([ENC,algo,os.path.join(G,"_hr_in.bin"),out],capture_output=True,text=True)
    return open(out,'rb').read(), p.stdout.strip()

def parse_blocks(data):
    pos=0; out=[]
    while pos<len(data):
        tag=data[pos]
        if tag==0xFF: break
        if tag==0x00:
            (ds,)=struct.unpack_from('<I',data,pos+1); out.append(None); pos+=5+ds
        elif tag==0x01:
            (ds,)=struct.unpack_from('<I',data,pos+1); (bo,)=struct.unpack_from('<H',data,pos+5); (fo,)=struct.unpack_from('<H',data,pos+7)
            (flags,tok_c,len_c,lit_c,dist_c)=struct.unpack_from('<HHHHH',data,pos+fo)
            modes=[(flags>>0)&7,(flags>>3)&7,(flags>>6)&7,(flags>>9)&7]
            bytereg=data[pos+9:pos+bo]
            cur=0; parts={}
            for i,(nm,c) in enumerate([("lit",lit_c),("tok",tok_c),("len",len_c),("dist",dist_c)]):
                m=modes[i]
                if m==0: parts[nm]=bytereg[cur:cur+c]; cur+=c
                elif m==1: parts[nm]=b"" if c==0 else bytereg[cur:cur+1]; cur+=0 if c==0 else 1
                else: parts[nm]=None
            toks = parts['tok']*tok_c if modes[1]==1 and parts['tok'] else parts['tok']
            lens = parts['len']*len_c if modes[2]==1 and parts['len'] else parts['len']
            dists = parts['dist']*dist_c if modes[3]==1 and parts['dist'] else parts['dist']
            out.append(dict(ds=ds,modes=modes,tok_c=tok_c,len_c=len_c,lit_c=lit_c,dist_c=dist_c,toks=toks,lens=lens,dists=dists,lit=parts['lit']))
            pos+=fo+10
        else: break
    return out

def replay_one(b):
    if b is None or b['toks'] is None: return None
    toks=b['toks']; lens=b['lens']; lc=list(lens) if lens else []; cur=0
    tot=1; det=[]
    di=0
    dists=list(b['dists']) if b['dists'] else []
    # recent sim (hypothesized) to track, but for replay tot only need lens
    for t in toks:
        ls=(t>>6)&3; new=(t>>5)&1
        esc=31 if new else 7; short=(t&0x1f) if new else (t&7)
        if ls!=3: lr=ls
        else:
            if cur>=len(lc): return ("OVER-LIT",det)
            e=lc[cur]; cur+=1
            if e==255:
                if cur+4>len(lc): return ("OVER-U32",det)
                u=lc[cur]|(lc[cur+1]<<8)|(lc[cur+2]<<16)|(lc[cur+3]<<24); cur+=4; e=u
            lr=3+e
        if short!=esc: mc=short
        else:
            if cur>=len(lc): return ("OVER-MATCH",det)
            e=lc[cur]; cur+=1
            if e==255:
                if cur+4>len(lc): return ("OVER-U32",det)
                u=lc[cur]|(lc[cur+1]<<8)|(lc[cur+2]<<16)|(lc[cur+3]<<24); cur+=4; e=u
            mc=esc+e
        ml=mc+2; tot+=lr+ml
        rep=(t>>3)&3 if not new else None
        det.append((f"0x{t:02x}",ls,new,rep,short,mc,ml,lr))
    return (tot,det,cur,len(lc))

# Test 1: three distinct distances then reuse first
# D10: "ABCDEFGHIJ"*k (period10, distance10), D2: "XY"*k (d2), then "ABCDEFGHIJ" again (should reuse D10)
base10=b"ABCDEFGHIJ"
payload=base10*30 + b"XY"*50 + base10*10
for algo in ["e05","e01"]:
    data,info=enc(payload,algo)
    print(f"=== 3dist-reuse algo={algo} in={len(payload)} {info} enc={len(data)}")
    for bi,b in enumerate(parse_blocks(data)):
        if b is None: print(f"  block{bi} RAW"); continue
        print(f"  block{bi} ds={b['ds']} modes={b['modes']} tok_c={b['tok_c']} len_c={b['len_c']} lit_c={b['lit_c']} dist_c={b['dist_c']}")
        print(f"    toks={b['toks'].hex(' ') if b['toks'] else '<H>'} lens={b['lens'].hex(' ') if b['lens'] else '(none)'} dists={b['dists'].hex(' ') if b['dists'] else '(none)'}")
        r=replay_one(b)
        if r and len(r)==4:
            tot,det,cur,n=r
            print(f"    replay tot={tot} ds={b['ds']} {'OK' if tot==b['ds'] else 'OVER+'+str(tot-b['ds'])}")
            for d in det: print(f"      {d}")

# Test 2: brute-force small random structured inputs, hunt rep1/2/3 and rep len 1..5 counted
print()
print("=== brute hunt ===")
random.seed(99)
found_rep={1:[],2:[],3:[]}
found_replen={1:0,2:0,3:0,4:0,5:0}
for trial in range(300):
    # random composition: chunks of runs/periods with random separators
    parts=[]
    for _ in range(random.randint(2,4)):
        c=random.choice(["run","per2","per5","lit"])
        if c=="run": parts.append(bytes([random.randrange(65,91)])*random.randint(20,80))
        elif c=="per2": parts.append(b"PQ"*random.randint(10,40))
        elif c=="per5": parts.append(b"VWXYZ"*random.randint(6,20))
        else: parts.append(bytes(random.randrange(97,123) for _ in range(random.randint(3,12))))
    payload=b"".join(parts)
    data,_=enc(payload)
    if not data or data[0]!=0x01: continue
    blocks=parse_blocks(data)
    if len(blocks)!=1: continue
    b=blocks[0]
    if b['toks'] is None or b['modes'][1]==2: continue
    r=replay_one(b)
    if not r or len(r)!=4: continue
    tot,det,cur,n=r
    if tot!=b['ds']: continue  # only counted (no terminator overrun) for len 1..5 hunt; but rep idx can be OVER too? include all?
    for (hx,ls,new,rep,short,mc,ml,lr) in det:
        if not new and rep in (1,2,3) and len(found_rep[rep])<3:
            found_rep[rep].append((trial,payload[:60],hx,ls,rep,short,mc,ml))
        if not new and short in (1,2,3,4,5) and mc==short:  # direct
            if found_replen[short]==0:
                found_replen[short]+=1
                print(f"  rep direct len{short} (ml{ml}) trial={trial} tok={hx} payload={payload[:80]}")
for rep in (1,2,3):
    print(f"rep{rep}: {len(found_rep[rep])} examples")
    for ex in found_rep[rep][:3]:
        print(f"  trial={ex[0]} tok={ex[2]} ls={ex[3]} rep={ex[4]} short={ex[5]} mc={ex[6]} ml={ex[7]} pre={ex[1][:60]}")
