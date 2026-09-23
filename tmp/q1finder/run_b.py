#!/usr/bin/env python3
"""run_b.py — hash-width probe: near partial K vs far full."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
from run_cell import run_one
ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder"
import subprocess, hashlib, json
import parse as P

def build_partial(N, Pc, d1, d2, Lfar, Knear, seed):
    buf = B.gen_filler(N, seed)
    island_far = B.pick_island(Lfar, seed)
    # plant far full at Q2 and P
    for Q in [Pc-d2, Pc]:
        buf[Q:Q+Lfar] = island_far
    # plant near partial K at Q1: first K = island[0:K], rest random differing
    Q1 = Pc-d1
    # ensure Q1+K within bounds and disjoint? K<=Lfar, Q1+Lfar may overlap P? Lfar=12,d1=12 => Q1+Lfar=P, touching. For partial, still plant K at Q1, guard at Q1+K
    buf[Q1:Q1+Knear] = island_far[:Knear]
    # guard at Q1+K to break (ensure != island[K])
    if Knear < Lfar and Q1+Knear < N:
        # Q1+K may equal P when K==? Q1+K = P-12+K. For K<12, Q1+K < P, inside near-copy region (filler). Set to differ from island[K]
        want = island_far[Knear]
        # pick differing value
        cur = buf[Q1+Knear]
        if cur == want:
            buf[Q1+Knear] = (want+1)%256
        # also ensure rest of near region (Q1+K+1 .. Q1+Lfar-1) doesn't accidentally match? Leave filler (random), but need to ensure it doesn't match island[K+1:] to extend? Since Q1+K already mismatches, lmax=K regardless of rest. Good.
        # But need to ensure Q1 region beyond K doesn't contain island bytes that could create longer match via different alignment? No, lmax at P for d1 is determined by forward compare from P vs Q1: first mismatch at K stops, length=K. Good.
    # guards for far (Q2 vs P) as usual
    B.guard_contest(buf, Pc, [d2], Lfar)
    # guard near backward: Q1-1 != P-1
    if Q1-1>=0 and Pc-1>=0 and buf[Q1-1]==buf[Pc-1]:
        buf[Q1-1]=(buf[Pc-1]+1)%256
    # helpers
    helps=B.plant_helpers(buf, Pc, Lfar)
    return buf, island_far, helps

def run_b_cell(name,N,Pc,d1,d2,Lfar,K,seed,trials=7):
    buf,isl,helps=build_partial(N,Pc,d1,d2,Lfar,K,seed)
    in_path=os.path.join(ROOT,"inputs",f"{name}.bin")
    out_path=os.path.join(ROOT,"out",f"{name}.lz")
    open(in_path,"wb").write(buf)
    QH=os.path.join(ROOT,"qh")
    r=subprocess.run([QH,hex(0xE05),in_path,out_path,str(trials)],capture_output=True,text=True)
    line=r.stdout.strip()
    kv={}
    for tok in line.split():
        if "=" in tok:
            k,v=tok.split("=",1); kv[k]=v
    enc=open(out_path,"rb").read() if os.path.exists(out_path) else b""
    sha=hashlib.sha256(enc).hexdigest()[:16] if enc else "empty"
    blocks,endpos,ok=P.walk(enc) if enc else ([],0,False)
    # parse/solve as in run_one (duplicate for custom buf)
    infos=[]; recent=[1,1,1,1]; out_off=0; solvable=True; huff=False
    for b in blocks:
        if b["tag"]==0:
            infos.append(([],out_off,out_off+b["ds"],True,{})); out_off+=b["ds"]
        else:
            f=P.parse_footer(enc,b)
            ss=P.extract_substreams(enc,b,f)
            if ss is None: solvable=False; infos.append(([],out_off,out_off+b["ds"],False,{})); out_off+=b["ds"]; continue
            if ss["tok"] is None or ss["len"] is None or ss["dsym"] is None:
                huff=True; solvable=False; infos.append(([],out_off,out_off+b["ds"],False,{})); out_off+=b["ds"]; continue
            dists,evs,ok2=P.solve_distances(ss["tok"],ss["len"],ss["lit"],ss["dsym"],b["ds"],out_off,recent,lits_bytes=ss["lit"],inp=bytes(buf))
            if not ok2: solvable=False; infos.append(([],out_off,out_off+b["ds"],False,{})); out_off+=b["ds"]; continue
            infos.append((evs,out_off,out_off+b["ds"],False,{}))
            _,out2,rec2,_,_,_,_=P.replay_block(ss["tok"],ss["len"],ss["lit"],dists,b["ds"],out_off,recent)
            recent=rec2; out_off=out2
    verdict=P.classify_position(Pc,infos) if solvable else ("HUFFMAN" if huff else "UNSOLVED")
    l1=B.lmax_at(buf,Pc,d1); l2=B.lmax_at(buf,Pc,d2)
    ties=B.ties9_at(bytes(buf),Pc)
    return {"name":name,"K":K,"seed":seed,"enc":int(kv.get("out",-1)),"ns_min":kv.get("enc_min"),"verdict":verdict,"l_d1":l1,"l_d2":l2,"ties9":[d for d,_ in ties],"sha":sha}

if __name__=="__main__":
    for K in range(2,13):
        for s in [1,2,3,4]:
            r=run_b_cell(f"B-K{K}-s{s}",300,200,12,40,12,K,s)
            print(f"{r['name']} K={K} enc={r['enc']} ns={r['ns_min']} verdict={r['verdict']} l1={r['l_d1']} l2={r['l_d2']} ties={r['ties9']}",flush=True)
        print(f"CHECKPOINT B K={K} done",flush=True)
