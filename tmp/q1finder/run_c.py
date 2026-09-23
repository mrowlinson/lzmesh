#!/usr/bin/env python3
"""run_c.py — slot-count: N colliding candidates at P."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B, parse as P, subprocess, random
ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder"

def build_N(Nc, Pc, L, seed, Ntotal=8000, base_d=12, step=16):
    buf=B.gen_filler(Ntotal,seed)
    isl=B.pick_island(L,seed)
    dists=[base_d+i*step for i in range(Nc)]
    for d in dists+[0]:
        Q=Pc-d if d!=0 else Pc
        assert 0<=Q and Q+L<=Ntotal, f"OOB Nc={Nc} d={d}"
        buf[Q:Q+L]=isl
    # guards per candidate
    for d in dists:
        Q=Pc-d
        if Q-1>=0 and Pc-1>=0 and buf[Q-1]==buf[Pc-1]:
            buf[Q-1]=(buf[Pc-1]+1)%256
        if Q+L<Ntotal and Pc+L<Ntotal:
            if Q+L==Pc:
                if buf[Pc]==buf[Pc+L]:
                    buf[Pc+L]=(buf[Pc]+1)%256
            else:
                if buf[Q+L]==buf[Pc+L]:
                    buf[Q+L]=(buf[Pc+L]+1)%256
    B.plant_helpers(buf,Pc,L)
    # big helpers
    for H in [3000,3200]:
        if H+64<Ntotal:
            for i in range(64):
                buf[H+i]=buf[H-8+i]
    return buf,isl,dists

def run_one(name,buf,Pc,trials=7):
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
    for Nc in [2,3,4,5,6,8,12,16]:
        for s in [1,2]:
            buf,isl,dists=build_N(Nc,1000,12,s)
            v,kv=run_one(f"C-N{Nc}-s{s}",buf,1000)
            print(f"C Nc={Nc} s={s} dists={dists[:4]}...{dists[-1] if len(dists)>4 else ''} enc={kv.get('out')} ns={kv.get('enc_min')} verdict={v}",flush=True)
        print(f"CHECKPOINT C Nc={Nc} done",flush=True)
