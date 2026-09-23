#!/usr/bin/env python3
"""run_b2.py — hash-width on N8000 take regime + strong helpers."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B, parse as P, subprocess, hashlib
ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder"
from run_b import build_partial

def run_one(name, buf, Pc, d1, d2, trials=7):
    in_path=os.path.join(ROOT,"inputs",f"{name}.bin")
    out_path=os.path.join(ROOT,"out",f"{name}.lz")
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
    return verdict, kv, enc

if __name__=="__main__":
    for K in range(2,13):
        for s in [1,2,3,4]:
            N=8000; Pc=1000; d1=12; d2=40; Lf=12
            buf,isl,helps=build_partial(N,Pc,d1,d2,Lf,K,s)
            # strengthen: add 2 more big helpers far after (d8L64) to force COMP
            # place at 2000, 2100 (span-disjoint, absolute, same for all K/s? need filler-aware: use current buf bytes)
            for H in [2000, 2200]:
                # periodic d8 L64
                if H+64 < N:
                    for i in range(64):
                        buf[H+i]=buf[H-8+i]
            v,kv,enc=run_one(f"B2-K{K}-s{s}",buf,Pc,d1,d2)
            l1=B.lmax_at(buf,Pc,d1); l2=B.lmax_at(buf,Pc,d2)
            print(f"B2-K{K}-s{s} K={K} enc={kv.get('out')} ns={kv.get('enc_min')} verdict={v} l1={l1} l2={l2}",flush=True)
        print(f"CHECKPOINT B2 K={K} done",flush=True)
