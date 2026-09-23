#!/usr/bin/env python3
"""run_b3.py — single-candidate discovery threshold vs K and d."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B, parse as P, subprocess, hashlib, random
ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder"

def build_single(N,Pc,d,K,seed):
    buf=B.gen_filler(N,seed)
    isl=B.pick_island(K,seed)
    # plant at Q and P
    Q=Pc-d
    buf[Q:Q+K]=isl
    buf[Pc:Pc+K]=isl
    # guards: Q-1 != P-1, Q+K != P+K
    if Q-1>=0 and Pc-1>=0 and buf[Q-1]==buf[Pc-1]:
        buf[Q-1]=(buf[Pc-1]+1)%256
    if Q+K<N and Pc+K<N:
        if Q+K==Pc:
            if buf[Pc]==buf[Pc+K]:
                buf[Pc+K]=(buf[Pc]+1)%256
        else:
            if buf[Q+K]==buf[Pc+K]:
                buf[Q+K]=(buf[Pc+K]+1)%256
    # strong helpers to force COMP
    for H in [2000,2200]:
        if H+64<N and abs(H-Pc)>100 and abs(H-Q)>100:
            for i in range(64):
                buf[H+i]=buf[H-8+i]
    # also post-P helpers
    B.plant_helpers(buf,Pc,K)
    return buf,isl

def run_one(name,buf,Pc,d,trials=7):
    in_path=os.path.join(ROOT,"inputs",f"{name}.bin"); out_path=os.path.join(ROOT,"out",f"{name}.lz")
    open(in_path,"wb").write(buf)
    r=subprocess.run([os.path.join(ROOT,"qh"),hex(0xE05),in_path,out_path,str(trials)],capture_output=True,text=True)
    line=r.stdout.strip()
    kv=dict(t.split("=",1) for t in line.split() if "=" in t)
    enc=open(out_path,"rb").read() if os.path.exists(out_path) else b""
    blocks,_,_=P.walk(enc) if enc else ([],0,False)
    infos=[]; recent=[1,1,1,1]; out_off=0; solv=True; huff=False
    for b in blocks:
        if b["tag"]==0:
            infos.append(([],out_off,out_off+b["ds"],True,{})); out_off+=b["ds"]
        else:
            f=P.parse_footer(enc,b); ss=P.extract_substreams(enc,b,f)
            if ss is None: solv=False; infos.append(([],out_off,out_off+b["ds"],False,{})); out_off+=b["ds"]; continue
            if ss["tok"] is None or ss["len"] is None or ss["dsym"] is None:
                huff=True; solv=False; infos.append(([],out_off,out_off+b["ds"],False,{})); out_off+=b["ds"]; continue
            dists,evs,ok2=P.solve_distances(ss["tok"],ss["len"],ss["lit"],ss["dsym"],b["ds"],out_off,recent,lits_bytes=ss["lit"],inp=bytes(buf))
            if not ok2: solv=False; infos.append(([],out_off,out_off+b["ds"],False,{})); out_off+=b["ds"]; continue
            infos.append((evs,out_off,out_off+b["ds"],False,{}))
            _,out2,rec2,_,_,_,_=P.replay_block(ss["tok"],ss["len"],ss["lit"],dists,b["ds"],out_off,recent)
            recent=rec2; out_off=out2
    verdict=P.classify_position(Pc,infos) if solv else ("HUFFMAN" if huff else "UNSOLVED")
    return verdict,kv

if __name__=="__main__":
    for d in [12,64,256,1024]:
        for K in [2,3,4,5,6,7,8,9,10,12]:
            for s in [1,2]:
                N=8000; Pc=1000
                if Pc-d<0: continue
                buf,_=build_single(N,Pc,d,K,s)
                # verify lmax
                l=B.lmax_at(buf,Pc,d)
                v,kv=run_one(f"B3-d{d}-K{K}-s{s}",buf,Pc,d)
                print(f"B3 d={d} K={K} s={s} lmax={l} enc={kv.get('out')} ns={kv.get('enc_min')} verdict={v}",flush=True)
        print(f"CHECKPOINT B3 d={d} done",flush=True)
