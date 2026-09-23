#!/usr/bin/env python3
"""run_e.py — periodic first-match picks (d12-of-4..20 etc)."""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B, parse as P, subprocess
ROOT="/Users/mrowlinson/Projects/LZMESH-cleanroom/tmp/q1finder"

def build_periodic(N,Pc,d1,d2,L,seed):
    buf=B.gen_filler(N,seed)
    # island must be period-d1 (to satisfy overlap constraints when L>d1)
    # generate base d1 bytes, repeat to L
    r=random.Random(seed ^ 0x51ab)
    base=r.randbytes(d1)
    isl=bytes(base[i % d1] for i in range(L))
    # plant at Q1,Q2,P (overlaps ok since periodic)
    for Q in [Pc-d1, Pc-d2, Pc]:
        assert 0<=Q and Q+L<=N, f"OOB {Q}"
        buf[Q:Q+L]=isl
    # guards: break periodicity before first span and after last? Spans may overlap/cover [Pc-d2, Pc+L).
    # To limit matches to exactly the periodic region, set guards at region edges differing from periodic extension.
    # Region = [min(Q1,Q2), max(Q1,Q2,P)+L) = [Pc-d2, Pc+L) since d2>d1.
    # Guard before: buf[Pc-d2-1] != periodic value (base[(L-1?)...]? Actually periodic extension backwards: buf[Pc-d2-1] should != base[(-1)%d1]? Since region starts with isl[0]=base[0], preceding byte in periodic infinite would be base[(d1-1)]? Set differing.
    # Guard after: buf[Pc+L] != base[L % d1]
    if Pc-d2-1>=0:
        want=base[(d1-1)%d1]  # periodic predecessor of isl[0]
        if buf[Pc-d2-1]==want:
            buf[Pc-d2-1]=(want+1)%256
    if Pc+L<N:
        want=base[L % d1]
        if buf[Pc+L]==want:
            buf[Pc+L]=(want+1)%256
    # helpers after (ensure disjoint from periodic region: region ends Pc+L, helpers at Pc+L+64)
    B.plant_helpers(buf,Pc,L)
    for H in [7000,7200]:
        if H+64<N and H>Pc+L+100:
            for i in range(64):
                buf[H+i]=buf[H-8+i]
    return buf,isl

def run_one(name,buf,Pc,trials=7):
    in_p=os.path.join(ROOT,"inputs",f"{name}.bin"); out_p=os.path.join(ROOT,"out",f"{name}.lz")
    open(in_p,"wb").write(buf)
    rr=subprocess.run([os.path.join(ROOT,"qh"),hex(0xE05),in_p,out_p,str(trials)],capture_output=True,text=True)
    line=rr.stdout.strip()
    kv=dict(t.split("=",1) for t in line.split() if "=" in t)
    enc=open(out_p,"rb").read() if os.path.exists(out_p) else b""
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
    return verdict,kv,blocks

if __name__=="__main__":
    cases=[
        ("E-d4-20-L20-P5000",8000,5000,4,20,20),
        ("E-d8-40-L12-P5000",8000,5000,8,40,12),
        ("E-d8-40-L20-P5000",8000,5000,8,40,20),
        ("E-d8-40-L32-P5000",8000,5000,8,40,32),
        ("E-d4-20-L12-P5000",8000,5000,4,20,12),
        ("E-d4-20-L16-P5000",8000,5000,4,20,16),
    ]
    for name,N,Pc,d1,d2,L in cases:
        for s in [1,2]:
            buf,isl=build_periodic(N,Pc,d1,d2,L,s)
            # enumerate candidates at Pc
            ties=B.ties9_at(bytes(buf),Pc)
            v,kv,_=run_one(f"{name}-s{s}",buf,Pc)
            print(f"{name} s={s} enc={kv.get('out')} ns={kv.get('enc_min')} verdict={v} ties9={[d for d,_ in ties][:12]} nties={len(ties)}",flush=True)
            # full lengths for top candidates
            for d,_ in ties[:12]:
                print(f"    d={d} lmax={B.lmax_at(buf,Pc,d)}",flush=True)
        print(f"CHECKPOINT E {name} done",flush=True)
